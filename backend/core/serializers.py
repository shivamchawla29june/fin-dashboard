"""
Serializers for the financial app API
"""
from rest_framework import serializers
from .models import Account, Category, Transaction, Budget, SpendingInsight


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model"""
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'category_type', 'color', 'icon', 'is_default', 'created_at']


class AccountSerializer(serializers.ModelSerializer):
    """Serializer for Account model"""
    
    class Meta:
        model = Account
        fields = [
            'id', 'name', 'account_type', 'bank_name', 'account_number', 
            'routing_number', 'current_balance', 'available_balance', 
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class TransactionSerializer(serializers.ModelSerializer):
    """Serializer for Transaction model"""
    account_name = serializers.CharField(source='account.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_color = serializers.CharField(source='category.color', read_only=True)
    
    class Meta:
        model = Transaction
        fields = [
            'id', 'account', 'account_name', 'category', 'category_name', 'category_color',
            'amount', 'transaction_type', 'description', 'merchant', 'reference_number',
            'transaction_date', 'posted_date', 'is_recurring', 'confidence_score', 
            'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class BudgetSerializer(serializers.ModelSerializer):
    """Serializer for Budget model"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_color = serializers.CharField(source='category.color', read_only=True)
    
    class Meta:
        model = Budget
        fields = [
            'id', 'category', 'category_name', 'category_color', 'amount', 
            'period', 'start_date', 'end_date', 'is_active', 'alert_threshold',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class SpendingInsightSerializer(serializers.ModelSerializer):
    """Serializer for SpendingInsight model"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_color = serializers.CharField(source='category.color', read_only=True)
    
    class Meta:
        model = SpendingInsight
        fields = [
            'id', 'insight_type', 'title', 'description', 'category', 
            'category_name', 'category_color', 'amount', 'period_start', 
            'period_end', 'is_read', 'priority', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
