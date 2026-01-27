from django.db import models
from django.conf import settings
from apps.accounts.models import User
import uuid

class Company(models.Model):
    manager = models.OneToOneField(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name="company"
    )
    name = models.CharField(max_length=200)
    national_id = models.CharField(max_length=20, unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=11)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='employee'
    )
    company = models.ForeignKey(
        'Company',
        on_delete=models.CASCADE,
        related_name='employees'
    )

    credit_limit = models.DecimalField(max_digits=12, decimal_places=2)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.company.name}"