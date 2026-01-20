from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLES = (
        ('company_manager', 'Company Manager'),
        ('employee', 'Employee'),
    )
    phone = models.CharField(max_length=11, unique=True)
    role = models.CharField(max_length=20, choices=ROLES)

    def __str__(self):
        return self.username
