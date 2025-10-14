from django.shortcuts import render,redirect
from .models import Expense
from .forms import ExpenseForms
from django.contrib import messages

def index(request):
    expenses = Expense.objects.all()

    sum = 0
    count = 0

    for expense in expenses:
        sum += int(expense.amount)
        count += 1

    context = {
        'jami_miqdor': sum,
        'jami_soni': count,
        'expenses': expenses
    }

    return render(request, 'core/index.html', context)


def add_expense(request):
    if request.method=="POST":
        form = ExpenseForms(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,"Harajat qo'shildi")
        return redirect("index")
        
def delete_expense(request,pk):
    if request.method=="POST":
        expense = Expense.objects.get(id=pk)
        expense.delete()
    return redirect("index")