from django.db import models

# Create your models here.
class Expense(models.Model):
    description = models.CharField(max_length=200)
    amount = models.CharField()
    category = models.CharField(choices=[
        ('Food','Food'),
        ('Transport','Transport'),
        ('Shopping','Shopping'),
        ('Entertaiment','Entertaiment'),
        ('Bills','bills')
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=[
        ('Eski','Eski'),
        ('Yangi','Yangi')
    ],default='Yangi')

    def __str__(self):
        return f"{self.description}-{self.amount}-{self.category}"