
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from decimal import Decimal

from .models import Transaction
from .forms import TransactionForm


# Dashboard
def dashboard(request):

    total_income = (
        Transaction.objects
        .filter(transaction_types='income')
        .aggregate(total=Sum('amount'))['total']
        or Decimal('0.00')
    )

    total_expenses = (
        Transaction.objects
        .filter(transaction_types='expense')
        .aggregate(total=Sum('amount'))['total']
        or Decimal('0.00')
    )

    balance = total_income - total_expenses

    recent_transactions = Transaction.objects.order_by(
        '-date', '-created_at'
    )[:5]

    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'balance': balance,
        'recent_transactions': recent_transactions,
    }

    return render(request, 'expenses/dashboard.html', context)


# Add Transaction
def add_transaction(request):

    if request.method == 'POST':
        form = TransactionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = TransactionForm()

    return render(
        request,
        'expenses/add_transaction.html',
        {'form': form}
    )

def transaction_list(request):
    transactions = Transaction.objects.all().order_by(
        '-date', '-created_at'
    )

    # Remaining search and filter logic


# View, Search and Filter Transactions
def transaction_list(request):

    transactions = Transaction.objects.all().order_by(
        '-date', '-created_at'
    )

    search_query = request.GET.get('search', '')
    transaction_type = request.GET.get('type', '')
    category = request.GET.get('category', '')

    if search_query:
        transactions = transactions.filter(
            title__icontains=search_query
        )

    if transaction_type in ['income', 'expense']:
        transactions = transactions.filter(
            transaction_types=transaction_type
        )

    if category:
        transactions = transactions.filter(
            category=category
        )

    categories = (
        Transaction.objects
        .values_list('category', flat=True)
        .distinct()
        .order_by('category')
    )

    context = {
        'transactions': transactions,
        'categories': categories,
        'search_query': search_query,
        'selected_type': transaction_type,
        'selected_category': category,
    }

    return render(
        request,
        'expenses/transaction_list.html',
        context
    )


# Edit Transaction
def edit_transaction(request, pk):

    transaction = get_object_or_404(Transaction, pk=pk)

    if request.method == 'POST':
        form = TransactionForm(
            request.POST,
            instance=transaction
        )

        if form.is_valid():
            form.save()
            return redirect('transaction_list')

    else:
        form = TransactionForm(instance=transaction)

    return render(
        request,
        'expenses/edit_transaction.html',
        {
            'form': form,
            'transaction': transaction
        }
    )


# Delete Transaction
def delete_transaction(request, pk):

    transaction = get_object_or_404(Transaction, pk=pk)

    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')

    return render(
        request,
        'expenses/delete_transaction.html',
        {'transaction': transaction}
    )
