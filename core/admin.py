from django.contrib import admin,messages
from unfold.admin import ModelAdmin
from .models import Expense
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from unfold.forms import AdminPasswordChangeForm,UserChangeForm,UserCreationForm

admin.site.unregister(User)

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Expense)
class ExtenseAdmin(ModelAdmin):
    list_display = ['description','amount','category','status']
    actions = ['statusni_eski_qilish']
    search_fields = ['description']
    list_filter = ['status','category']


    @admin.action(description="Xarajatni eskiga o'zgartirish")
    def statusni_eski_qilish(self,request,queryset):
        queryset.update(status='Eski')  
        messages.add_message(request,messages.SUCCESS,"Status eskiga o'zgartirildi!")
