from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name="index"),
    path('create/',views.add_expense,name="create_expense"),
    path('delete/<int:pk>',views.delete_expense,name='delete_expense')
]
