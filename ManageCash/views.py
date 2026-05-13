from django.shortcuts import render, redirect
from ManageCash.forms import *
from django.contrib import messages
from django.contrib.auth import login, logout
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

def register_page(request):
    if request.method == "POST":
        form_data = RegistrationForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request, 'Registration Successfully')
            return redirect('login_page')

    form_data = RegistrationForm()
    context = {
        'form_data':form_data,
        'form_title':'User Registration Form',
        'form_btn': 'Register'
    }
    return render(request, 'master/base_form.html',context)

def login_page(request):
    if request.method == 'POST':
        form_data = LoginForm(request, request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(request, user)
            messages.success(request, 'Login Successfully')
            return redirect('dashboard_page')

    form_data = LoginForm()
    context = {
        'form_data':form_data,
        'form_title':'Login Form',
        'form_btn': 'Login'
    }   
    return render(request, 'master/base_form.html',context) 

@login_required
def logout_page(request):
    
    logout(request)
    return redirect('login_page')

@login_required
def dashboard_page(request):

    cash_data = TransactionModel.objects.filter(user=request.user, transaction_type='add_cash')
    expense_data = TransactionModel.objects.filter(user=request.user, transaction_type='add_expense')

    total_cash = cash_data.aggregate(
        total=Sum('amount')
    )['total'] or 0

    total_expense = expense_data.aggregate(
        total=Sum('amount')
    )['total'] or 0

    current_balance = total_cash - total_expense

    context = {
        'cash_data': cash_data,          
        'expense_data': expense_data,    
        'total_cash': total_cash,
        'total_expense': total_expense,
        'current_balance': current_balance,
    }

    return render(request, 'dashboard.html', context)


@login_required
def cash_list(request):

    cash_data = TransactionModel.objects.filter(user=request.user, transaction_type='add_cash')
    context = {
        'cash_data': cash_data

    }
    return render(request, 'cash_list.html',context)


@login_required
def expense_list(request):

    expense_data = TransactionModel.objects.filter(user=request.user, transaction_type='add_expense')
    context = {
        'expense_data': expense_data

    }
    return render(request, 'expense_list.html',context)


@login_required
def add_Transaction(request):
    if request.method == 'POST':
        form_data = TransactionForm(request.POST)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = request.user
            data.save()
            
            messages.success(request, 'Add Transaction Successfully')
            return redirect('cash_list')
      
    form_data = TransactionForm()
    context = {
        'form_data':form_data,
        'form_title':'Add Cash Page',
        'form_btn': 'Add Cash'
    }  
    return render(request, 'master/base_form.html',context)


@login_required
def update_transaction(request, id):
    cash_data = TransactionModel.objects.get(id=id)
    if request.method == 'POST':
        form_data = TransactionForm(request.POST,instance=cash_data)
        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = request.user
            data.save()
            messages.success(request, 'Transaction Update Successfully')
            return redirect('cash_list')
      
    form_data = TransactionForm(instance=cash_data)
    context = {
        'form_data':form_data,
        'form_title':'Update Transaction Page',
        'form_btn': 'Update Transaction'
    }  
    return render(request, 'master/base_form.html',context)


@login_required
def delete_transaction(request, id):

    TransactionModel.objects.get(id=id).delete()
    messages.success(request, 'Transaction Delete Successfully')
    return redirect('cash_list')
