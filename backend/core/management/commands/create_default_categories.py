"""
Management command to create default transaction categories
"""
from django.core.management.base import BaseCommand
from core.models import Category


class Command(BaseCommand):
    help = 'Create default transaction categories'

    def handle(self, *args, **options):
        """Create default categories for the financial app"""
        
        # Income categories
        income_categories = [
            {'name': 'Salary', 'category_type': 'income', 'color': '#10B981', 'icon': 'work'},
            {'name': 'Freelance', 'category_type': 'income', 'color': '#3B82F6', 'icon': 'laptop'},
            {'name': 'Investment Returns', 'category_type': 'income', 'color': '#8B5CF6', 'icon': 'trending_up'},
            {'name': 'Other Income', 'category_type': 'income', 'color': '#6B7280', 'icon': 'attach_money'},
        ]
        
        # Expense categories
        expense_categories = [
            {'name': 'Food & Dining', 'category_type': 'expense', 'color': '#EF4444', 'icon': 'restaurant'},
            {'name': 'Transportation', 'category_type': 'expense', 'color': '#F59E0B', 'icon': 'directions_car'},
            {'name': 'Entertainment', 'category_type': 'expense', 'color': '#EC4899', 'icon': 'movie'},
            {'name': 'Shopping', 'category_type': 'expense', 'color': '#8B5CF6', 'icon': 'shopping_bag'},
            {'name': 'Utilities', 'category_type': 'expense', 'color': '#06B6D4', 'icon': 'home'},
            {'name': 'Healthcare', 'category_type': 'expense', 'color': '#10B981', 'icon': 'local_hospital'},
            {'name': 'Education', 'category_type': 'expense', 'color': '#3B82F6', 'icon': 'school'},
            {'name': 'Travel', 'category_type': 'expense', 'color': '#F97316', 'icon': 'flight'},
            {'name': 'Insurance', 'category_type': 'expense', 'color': '#6366F1', 'icon': 'security'},
            {'name': 'Other Expenses', 'category_type': 'expense', 'color': '#6B7280', 'icon': 'receipt'},
        ]
        
        # Transfer categories
        transfer_categories = [
            {'name': 'Transfer', 'category_type': 'transfer', 'color': '#6B7280', 'icon': 'swap_horiz'},
            {'name': 'Savings', 'category_type': 'transfer', 'color': '#10B981', 'icon': 'savings'},
        ]
        
        all_categories = income_categories + expense_categories + transfer_categories
        
        created_count = 0
        for category_data in all_categories:
            category, created = Category.objects.get_or_create(
                name=category_data['name'],
                defaults={
                    'category_type': category_data['category_type'],
                    'color': category_data['color'],
                    'icon': category_data['icon'],
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {category.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Category already exists: {category.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} new categories')
        )
