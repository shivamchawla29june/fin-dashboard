"""
Bank integration service using Plaid API
"""
import os
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from decimal import Decimal

import plaid
from plaid.api import plaid_api
from plaid.model.transactions_get_request import TransactionsGetRequest
from plaid.model.accounts_get_request import AccountsGetRequest
from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
from plaid.model.link_token_create_request import LinkTokenCreateRequest
from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
from plaid.model.products import Products
from plaid.model.country_code import CountryCode

from django.conf import settings
from django.contrib.auth.models import User
from ..models import Account, Transaction, Category

logger = logging.getLogger(__name__)


class PlaidService:
    """Service for integrating with Plaid API"""
    
    def __init__(self):
        self.client = plaid.ApiClient(
            plaid.Configuration(
                host=plaid.Environment.sandbox,  # Change to production in production
                api_key={
                    'clientId': os.getenv('PLAID_CLIENT_ID'),
                    'secret': os.getenv('PLAID_SECRET'),
                }
            )
        )
        self.plaid_client = plaid_api.PlaidApi(self.client)
    
    def create_link_token(self, user: User) -> str:
        """Create a link token for Plaid Link"""
        try:
            request = LinkTokenCreateRequest(
                products=[Products('transactions')],
                client_name="Financial App",
                country_codes=[CountryCode('US')],
                language='en',
                user=LinkTokenCreateRequestUser(
                    client_user_id=str(user.id)
                )
            )
            
            response = self.plaid_client.link_token_create(request)
            return response['link_token']
        except Exception as e:
            logger.error(f"Error creating link token: {e}")
            raise
    
    def exchange_public_token(self, public_token: str, user: User) -> str:
        """Exchange public token for access token"""
        try:
            request = ItemPublicTokenExchangeRequest(public_token=public_token)
            response = self.plaid_client.item_public_token_exchange(request)
            access_token = response['access_token']
            
            # Store access token in user's session or database
            # In production, encrypt this token
            user.profile.plaid_access_token = access_token
            user.profile.save()
            
            return access_token
        except Exception as e:
            logger.error(f"Error exchanging public token: {e}")
            raise
    
    def get_accounts(self, access_token: str, user: User) -> List[Account]:
        """Fetch and sync accounts from Plaid"""
        try:
            request = AccountsGetRequest(access_token=access_token)
            response = self.plaid_client.accounts_get(request)
            
            accounts = []
            for account_data in response['accounts']:
                account, created = Account.objects.get_or_create(
                    user=user,
                    plaid_account_id=account_data['account_id'],
                    defaults={
                        'name': account_data['name'],
                        'account_type': self._map_account_type(account_data['type']),
                        'bank_name': account_data.get('institution_id', 'Unknown'),
                        'current_balance': Decimal(str(account_data['balances']['current'] or 0)),
                        'available_balance': Decimal(str(account_data['balances']['available'] or 0)),
                    }
                )
                
                # Update existing account
                if not created:
                    account.current_balance = Decimal(str(account_data['balances']['current'] or 0))
                    account.available_balance = Decimal(str(account_data['balances']['available'] or 0))
                    account.save()
                
                accounts.append(account)
            
            return accounts
        except Exception as e:
            logger.error(f"Error fetching accounts: {e}")
            raise
    
    def get_transactions(self, access_token: str, user: User, 
                        start_date: datetime = None, 
                        end_date: datetime = None) -> List[Transaction]:
        """Fetch and sync transactions from Plaid"""
        try:
            if not start_date:
                start_date = datetime.now() - timedelta(days=30)
            if not end_date:
                end_date = datetime.now()
            
            request = TransactionsGetRequest(
                access_token=access_token,
                start_date=start_date.date(),
                end_date=end_date.date()
            )
            response = self.plaid_client.transactions_get(request)
            
            transactions = []
            for transaction_data in response['transactions']:
                # Find the account
                try:
                    account = Account.objects.get(
                        user=user,
                        plaid_account_id=transaction_data['account_id']
                    )
                except Account.DoesNotExist:
                    logger.warning(f"Account not found for transaction: {transaction_data['account_id']}")
                    continue
                
                # Create or update transaction
                transaction, created = Transaction.objects.get_or_create(
                    user=user,
                    plaid_transaction_id=transaction_data['transaction_id'],
                    defaults={
                        'account': account,
                        'amount': Decimal(str(abs(transaction_data['amount']))),
                        'transaction_type': 'debit' if transaction_data['amount'] > 0 else 'credit',
                        'description': transaction_data['name'],
                        'merchant': transaction_data.get('merchant_name', ''),
                        'transaction_date': datetime.strptime(
                            transaction_data['date'], '%Y-%m-%d'
                        ),
                        'plaid_category': transaction_data.get('category', []),
                    }
                )
                
                # Auto-categorize transaction
                if created:
                    self._auto_categorize_transaction(transaction)
                
                transactions.append(transaction)
            
            return transactions
        except Exception as e:
            logger.error(f"Error fetching transactions: {e}")
            raise
    
    def _map_account_type(self, plaid_type: str) -> str:
        """Map Plaid account type to our model"""
        mapping = {
            'depository': 'checking',
            'credit': 'credit',
            'loan': 'loan',
            'investment': 'investment',
            'other': 'other',
        }
        return mapping.get(plaid_type, 'other')
    
    def _auto_categorize_transaction(self, transaction: Transaction) -> None:
        """Auto-categorize transaction based on Plaid categories and ML"""
        try:
            # Get Plaid categories
            plaid_categories = transaction.plaid_category or []
            
            # Simple rule-based categorization
            category_name = self._categorize_by_rules(transaction.description, plaid_categories)
            
            if category_name:
                try:
                    category = Category.objects.get(name=category_name)
                    transaction.category = category
                    transaction.confidence_score = 0.8  # High confidence for rule-based
                    transaction.save()
                except Category.DoesNotExist:
                    logger.warning(f"Category not found: {category_name}")
            
        except Exception as e:
            logger.error(f"Error auto-categorizing transaction: {e}")
    
    def _categorize_by_rules(self, description: str, plaid_categories: List[str]) -> Optional[str]:
        """Simple rule-based categorization"""
        description_lower = description.lower()
        
        # Income patterns
        if any(word in description_lower for word in ['salary', 'payroll', 'deposit', 'income']):
            return 'Income'
        
        # Food patterns
        if any(word in description_lower for word in ['restaurant', 'food', 'grocery', 'supermarket', 'cafe']):
            return 'Food & Dining'
        
        # Transportation patterns
        if any(word in description_lower for word in ['gas', 'fuel', 'uber', 'lyft', 'taxi', 'parking']):
            return 'Transportation'
        
        # Entertainment patterns
        if any(word in description_lower for word in ['movie', 'netflix', 'spotify', 'entertainment', 'game']):
            return 'Entertainment'
        
        # Utilities patterns
        if any(word in description_lower for word in ['electric', 'water', 'internet', 'phone', 'utility']):
            return 'Utilities'
        
        # Healthcare patterns
        if any(word in description_lower for word in ['doctor', 'pharmacy', 'medical', 'health', 'hospital']):
            return 'Healthcare'
        
        # Shopping patterns
        if any(word in description_lower for word in ['amazon', 'store', 'shopping', 'retail']):
            return 'Shopping'
        
        return None


class SpendingAnalyzer:
    """Service for analyzing spending patterns and generating insights"""
    
    def __init__(self):
        pass
    
    def analyze_spending_trends(self, user: User, days: int = 30) -> Dict[str, Any]:
        """Analyze spending trends for a user"""
        from datetime import datetime, timedelta
        from django.db.models import Sum, Count
        from django.db.models.functions import TruncDay, TruncMonth
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # Get spending by category
        spending_by_category = Transaction.objects.filter(
            user=user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).values('category__name').annotate(
            total_amount=Sum('amount'),
            transaction_count=Count('id')
        ).order_by('-total_amount')
        
        # Get daily spending trend
        daily_spending = Transaction.objects.filter(
            user=user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).extra(
            select={'day': 'date(transaction_date)'}
        ).values('day').annotate(
            daily_total=Sum('amount')
        ).order_by('day')
        
        # Calculate total spending
        total_spending = sum(item['total_amount'] for item in spending_by_category)
        
        return {
            'total_spending': total_spending,
            'spending_by_category': list(spending_by_category),
            'daily_spending': list(daily_spending),
            'period_days': days,
            'average_daily_spending': total_spending / days if days > 0 else 0,
        }
    
    def detect_unusual_spending(self, user: User, threshold: float = 2.0) -> List[Dict[str, Any]]:
        """Detect unusual spending patterns"""
        from datetime import datetime, timedelta
        from django.db.models import Avg, StdDev
        from statistics import mean, stdev
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=90)  # Look at last 90 days
        
        # Get spending by category for the period
        category_spending = Transaction.objects.filter(
            user=user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).values('category__name').annotate(
            total_amount=Sum('amount'),
            avg_amount=Avg('amount'),
            count=Count('id')
        )
        
        unusual_spending = []
        
        for category in category_spending:
            if category['count'] > 5:  # Only analyze categories with enough data
                # Calculate if current spending is unusual
                recent_spending = Transaction.objects.filter(
                    user=user,
                    transaction_type='debit',
                    category__name=category['category__name'],
                    transaction_date__gte=end_date - timedelta(days=30)
                ).aggregate(total=Sum('amount'))['total'] or 0
                
                historical_avg = category['total_amount'] / category['count']
                
                if recent_spending > historical_avg * threshold:
                    unusual_spending.append({
                        'category': category['category__name'],
                        'recent_spending': recent_spending,
                        'historical_avg': historical_avg,
                        'deviation': (recent_spending - historical_avg) / historical_avg,
                    })
        
        return unusual_spending
    
    def generate_insights(self, user: User) -> List[Dict[str, Any]]:
        """Generate spending insights and recommendations"""
        insights = []
        
        # Analyze spending trends
        trends = self.analyze_spending_trends(user, 30)
        
        # Top spending category insight
        if trends['spending_by_category']:
            top_category = trends['spending_by_category'][0]
            insights.append({
                'type': 'category_analysis',
                'title': f"Top Spending Category: {top_category['category__name']}",
                'description': f"You spent ${top_category['total_amount']:.2f} on {top_category['category__name']} this month.",
                'priority': 2,
            })
        
        # Unusual spending insights
        unusual = self.detect_unusual_spending(user)
        for item in unusual:
            insights.append({
                'type': 'unusual_spending',
                'title': f"Unusual Spending in {item['category']}",
                'description': f"Your spending in {item['category']} is {item['deviation']:.1%} higher than usual.",
                'priority': 3,
            })
        
        # Budget alerts (if budgets exist)
        from ..models import Budget
        from datetime import date
        
        active_budgets = Budget.objects.filter(user=user, is_active=True)
        for budget in active_budgets:
            spent = Transaction.objects.filter(
                user=user,
                category=budget.category,
                transaction_type='debit',
                transaction_date__gte=budget.start_date,
                transaction_date__lte=budget.end_date
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            percentage_used = spent / budget.amount
            
            if percentage_used >= budget.alert_threshold:
                insights.append({
                    'type': 'budget_alert',
                    'title': f"Budget Alert: {budget.category.name}",
                    'description': f"You've used {percentage_used:.1%} of your ${budget.amount} budget.",
                    'priority': 3,
                })
        
        return insights
