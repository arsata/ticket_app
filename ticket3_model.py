from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    STATUS_CHOICES = [
        ('OPEN', 'باز'),
        ('INPR', 'در حال انجام'),
        ('CLOSED', 'بسته'),
    ]
    PRIORITY_CHOICES = [
        ('LOW', 'کم'),
        ('MED', 'متوسط'),
        ('HIGH', 'بالا'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=6, choices=PRIORITY_CHOICES, default='MED')
    status = models.CharField(max_length=6, choices=STATUS_CHOICES, default='OPEN')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

