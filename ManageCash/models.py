from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUserModel(AbstractUser):
    
    def __str__(self):
        return f'{self.username}'
    

class TransactionModel(models.Model):
    TRANSACTION_TYPE_CHOICES = [
      ('add_cash', 'Add Cash'),
      ('add_expense', 'Add Expense'),
    ]
    
    user = models.ForeignKey(
        CustomUserModel,
        on_delete=models.CASCADE,
        related_name='cash_info',
        null=True
        )
    source = models.CharField(max_length=200,null=True)
    datetime = models.DateTimeField(null=True)
    amount = models.FloatField(null=True)
    description = models.TextField(null=True)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICES, null=True)
    def __str__(self):
        return f'{self.user}'
    
