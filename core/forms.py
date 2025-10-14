from django import forms
from .models import Expense


class ExpenseForms(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ["description","category","amount"]