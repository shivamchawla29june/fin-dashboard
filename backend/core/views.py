from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import datetime, timedelta
from decimal import Decimal

from .models import Account, Category, Transaction, Budget, SpendingInsight
from .serializers import (
    AccountSerializer, CategorySerializer, TransactionSerializer, 
    BudgetSerializer, SpendingInsightSerializer
)
from .services.bank_integration import PlaidService, SpendingAnalyzer


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """Health check endpoint for monitoring."""
    return Response({
        'status': 'healthy',
        'message': 'Financial App API is running',
        'version': 'v1.0.0'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_info(request):
    """API information endpoint."""
    return Response({
        'name': 'Financial App API',
        'version': 'v1.0.0',
        'description': 'A financial app with bank integration and spending analysis',
        'endpoints': {
            'health': '/api/v1/core/health/',
            'info': '/api/v1/core/info/',
            'docs': '/swagger/',
        }
    }, status=status.HTTP_200_OK)


class AccountViewSet(viewsets.ModelViewSet):
    """ViewSet for managing bank accounts"""
    serializer_class = AccountSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        # For development, return all accounts if no user is authenticated
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            return Account.objects.filter(user=self.request.user)
        return Account.objects.none()
    
    @action(detail=False, methods=['post'])
    def create_link_token(self, request):
        """Create a Plaid link token for bank connection"""
        try:
            plaid_service = PlaidService()
            link_token = plaid_service.create_link_token(request.user)
            
            return Response({
                'link_token': link_token,
                'expiration': '30 minutes'
            })
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def exchange_public_token(self, request):
        """Exchange Plaid public token for access token"""
        try:
            plaid_service = PlaidService()
            public_token = request.data.get('public_token')
            
            if not public_token:
                return Response(
                    {'error': 'Public token required'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            access_token = plaid_service.exchange_public_token(public_token, request.user)
            
            return Response({
                'access_token': access_token,
                'message': 'Token exchanged successfully'
            })
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def sync_with_plaid(self, request):
        """Sync accounts with Plaid"""
        try:
            plaid_service = PlaidService()
            access_token = request.data.get('access_token')
            
            if not access_token:
                return Response(
                    {'error': 'Access token required'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            accounts = plaid_service.get_accounts(access_token, request.user)
            serializer = self.get_serializer(accounts, many=True)
            
            return Response({
                'message': f'Successfully synced {len(accounts)} accounts',
                'accounts': serializer.data
            })
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet for managing transaction categories"""
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        return Category.objects.all()
    
    @action(detail=False, methods=['get'])
    def spending_by_category(self, request):
        """Get spending breakdown by category"""
        days = int(request.query_params.get('days', 30))
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)
        
        spending = Transaction.objects.filter(
            user=request.user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).values('category__name', 'category__color').annotate(
            total_amount=Sum('amount'),
            transaction_count=Count('id')
        ).order_by('-total_amount')
        
        return Response(list(spending))


class TransactionViewSet(viewsets.ModelViewSet):
    """ViewSet for managing transactions"""
    serializer_class = TransactionSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        # For development, return all transactions if no user is authenticated
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            queryset = Transaction.objects.filter(user=self.request.user)
        else:
            queryset = Transaction.objects.none()
        
        # Filter by account
        account_id = self.request.query_params.get('account')
        if account_id:
            queryset = queryset.filter(account_id=account_id)
        
        # Filter by category
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        # Filter by date range
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        if start_date:
            queryset = queryset.filter(transaction_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(transaction_date__lte=end_date)
        
        return queryset
    
    @action(detail=False, methods=['post'])
    def sync_with_plaid(self, request):
        """Sync transactions with Plaid"""
        try:
            plaid_service = PlaidService()
            access_token = request.data.get('access_token')
            start_date = request.data.get('start_date')
            end_date = request.data.get('end_date')
            
            if not access_token:
                return Response(
                    {'error': 'Access token required'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Parse dates if provided
            start_dt = None
            end_dt = None
            if start_date:
                start_dt = datetime.fromisoformat(start_date)
            if end_date:
                end_dt = datetime.fromisoformat(end_date)
            
            transactions = plaid_service.get_transactions(
                access_token, request.user, start_dt, end_dt
            )
            serializer = self.get_serializer(transactions, many=True)
            
            return Response({
                'message': f'Successfully synced {len(transactions)} transactions',
                'transactions': serializer.data
            })
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def spending_summary(self, request):
        """Get spending summary for dashboard"""
        days = int(request.query_params.get('days', 30))
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)
        
        print(request.user, "request.user");
        
        # For development, return empty data if no user is authenticated
        if not (hasattr(request, 'user') and request.user.is_authenticated):
            return Response({
                'total_spending': 0,
                'top_categories': [],
                'recent_transactions': [],
                'period_days': days,
            })
        
        # Total spending
        total_spending = Transaction.objects.filter(
            user=request.user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        # Spending by category (top 5)
        top_categories = Transaction.objects.filter(
            user=request.user,
            transaction_type='debit',
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).values('category__name', 'category__color').annotate(
            total_amount=Sum('amount')
        ).order_by('-total_amount')[:5]
        
        # Recent transactions
        recent_transactions = Transaction.objects.filter(
            user=request.user,
            transaction_date__gte=start_date,
            transaction_date__lte=end_date
        ).order_by('-transaction_date')[:10]
        
        return Response({
            'total_spending': total_spending,
            'top_categories': list(top_categories),
            'recent_transactions': TransactionSerializer(recent_transactions, many=True).data,
            'period_days': days,
        })


class BudgetViewSet(viewsets.ModelViewSet):
    """ViewSet for managing budgets"""
    serializer_class = BudgetSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        # For development, return all budgets if no user is authenticated
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            return Budget.objects.filter(user=self.request.user)
        return Budget.objects.none()
    
    @action(detail=False, methods=['get'])
    def budget_status(self, request):
        """Get budget status and alerts"""
        from datetime import date
        
        # For development, return empty data if no user is authenticated
        if not (hasattr(request, 'user') and request.user.is_authenticated):
            return Response([])
        
        active_budgets = Budget.objects.filter(
            user=request.user, 
            is_active=True,
            start_date__lte=date.today(),
            end_date__gte=date.today()
        )
        
        budget_status = []
        for budget in active_budgets:
            spent = Transaction.objects.filter(
                user=request.user,
                category=budget.category,
                transaction_type='debit',
                transaction_date__gte=budget.start_date,
                transaction_date__lte=budget.end_date
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            percentage_used = (spent / budget.amount) * 100
            remaining = budget.amount - spent
            
            budget_status.append({
                'budget_id': budget.id,
                'category_name': budget.category.name,
                'budget_amount': budget.amount,
                'spent_amount': spent,
                'remaining_amount': remaining,
                'percentage_used': percentage_used,
                'alert_threshold': budget.alert_threshold * 100,
                'is_over_budget': spent > budget.amount,
                'is_near_limit': percentage_used >= budget.alert_threshold * 100,
            })
        
        return Response(budget_status)


class SpendingInsightViewSet(viewsets.ModelViewSet):
    """ViewSet for managing spending insights"""
    serializer_class = SpendingInsightSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        # For development, return all insights if no user is authenticated
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            return SpendingInsight.objects.filter(user=self.request.user)
        return SpendingInsight.objects.none()
    
    @action(detail=False, methods=['post'])
    def generate_insights(self, request):
        """Generate new spending insights"""
        try:
            analyzer = SpendingAnalyzer()
            insights_data = analyzer.generate_insights(request.user)
            
            # Create insight objects
            insights = []
            for insight_data in insights_data:
                insight = SpendingInsight.objects.create(
                    user=request.user,
                    insight_type=insight_data['type'],
                    title=insight_data['title'],
                    description=insight_data['description'],
                    priority=insight_data['priority'],
                    period_start=timezone.now().date() - timedelta(days=30),
                    period_end=timezone.now().date(),
                )
                insights.append(insight)
            
            serializer = self.get_serializer(insights, many=True)
            return Response({
                'message': f'Generated {len(insights)} insights',
                'insights': serializer.data
            })
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark insight as read"""
        insight = self.get_object()
        insight.is_read = True
        insight.save()
        return Response({'message': 'Insight marked as read'})