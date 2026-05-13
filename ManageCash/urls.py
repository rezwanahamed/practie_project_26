from django.urls import path
from ManageCash.views import *

urlpatterns = [
    path('', register_page, name='register_page'),
    path('login/', login_page, name='login_page'),
    path('logout/', logout_page, name='logout_page'),
    path('dashboard/', dashboard_page, name='dashboard_page'),
    path('cash-list/', cash_list, name='cash_list'),
    path('expense-list/', expense_list, name='expense_list'),
    path('add-transaction/', add_Transaction, name='add_transaction'),
    path('update-transaction/<int:id>/', update_transaction, name='update_transaction'),
    path('delete-transaction/<int:id>/', delete_transaction, name='delete_transaction'),
]
