from django.contrib import admin
from .models import Account, Category, Transaction, Budget, SpendingInsight


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['name', 'bank_name', 'account_type', 'current_balance', 'user', 'is_active', 'created_at']
    list_filter = ['account_type', 'is_active', 'created_at']
    search_fields = ['name', 'bank_name', 'user__username']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category_type', 'parent', 'color', 'is_default']
    list_filter = ['category_type', 'is_default']
    search_fields = ['name']
    readonly_fields = ['id', 'created_at']


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['description', 'amount', 'transaction_type', 'merchant', 'category', 'account', 'transaction_date']
    list_filter = ['transaction_type', 'category', 'account', 'transaction_date']
    search_fields = ['description', 'merchant', 'account__name']
    readonly_fields = ['id', 'created_at', 'updated_at']
    date_hierarchy = 'transaction_date'


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['category', 'amount', 'period', 'start_date', 'end_date', 'is_active', 'user']
    list_filter = ['period', 'is_active', 'start_date']
    search_fields = ['category__name', 'user__username']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(SpendingInsight)
class SpendingInsightAdmin(admin.ModelAdmin):
    list_display = ['title', 'insight_type', 'priority', 'is_read', 'user', 'created_at']
    list_filter = ['insight_type', 'priority', 'is_read', 'created_at']
    search_fields = ['title', 'description', 'user__username']
    readonly_fields = ['id', 'created_at']