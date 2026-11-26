from decimal import Decimal

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TransactionForm
from .models import Transaction


class BudgetListView(LoginRequiredMixin, ListView):
    model = Transaction
    template_name = "budget/transaction_list.html"
    context_object_name = "transactions"

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        income_total = Decimal("0")
        expense_total = Decimal("0")

        for transaction in context["transactions"]:
            if transaction.transaction_type == "income":
                income_total += transaction.amount
            else:
                expense_total += transaction.amount

        context["income_total"] = income_total
        context["expense_total"] = expense_total
        context["balance"] = income_total - expense_total
        return context


class TransactionCreateView(LoginRequiredMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "budget/transaction_form.html"
    success_url = reverse_lazy("budget_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TransactionOwnerMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.get_object().user_id == self.request.user.id


class TransactionUpdateView(TransactionOwnerMixin, UpdateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "budget/transaction_form.html"
    success_url = reverse_lazy("budget_list")


class TransactionDeleteView(TransactionOwnerMixin, DeleteView):
    model = Transaction
    template_name = "budget/transaction_confirm_delete.html"
    success_url = reverse_lazy("budget_list")
