from django.db import models

# Create your models here.
class Transaction(models.Model):
    TRANSACTION_TYPES = [('income','Income'),('expense','Expense')]

    title = models.CharField(max_length=40)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    transaction_types = models.CharField(max_length=20,choices=TRANSACTION_TYPES)
    category = models.CharField(max_length=30)
    date = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title