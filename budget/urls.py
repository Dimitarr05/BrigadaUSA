from django.urls import path

from .views import (
    BudgetListView,
    TransactionCreateView,
    TransactionDeleteView,
    TransactionUpdateView,
)

urlpatterns = [
    path("", BudgetListView.as_view(), name="budget_list"),
    path("add/", TransactionCreateView.as_view(), name="transaction_create"),
    path("<int:pk>/edit/", TransactionUpdateView.as_view(), name="transaction_update"),
    path("<int:pk>/delete/", TransactionDeleteView.as_view(), name="transaction_delete"),
]
