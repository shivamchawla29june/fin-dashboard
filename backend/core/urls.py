from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'core'

router = DefaultRouter()
router.register(r'accounts', views.AccountViewSet, basename='accounts')
router.register(r'categories', views.CategoryViewSet, basename='categories')
router.register(r'transactions', views.TransactionViewSet, basename='transactions')
router.register(r'budgets', views.BudgetViewSet, basename='budgets')
router.register(r'insights', views.SpendingInsightViewSet, basename='insights')

urlpatterns = [
    path('health/', views.health_check, name='health'),
    path('info/', views.api_info, name='info'),
    path('', include(router.urls)),
]