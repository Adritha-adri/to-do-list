from django.db import models

# Create your models here.
from user_app.models import User


class Task(models.Model):
    priority_choices = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    priority = models.CharField(max_length=20, choices=priority_choices)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Task_name = models.CharField(max_length=30)
    Created_date = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    