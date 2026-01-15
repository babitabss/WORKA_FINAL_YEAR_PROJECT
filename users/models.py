from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.exceptions import ValidationError



class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        
        ('employer', 'Employer'),
        ('job_seeker', 'Job Seeker'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    def save(self, *args, **kwargs):
        if self.role == 'admin' and CustomUser.objects.filter(role='admin').exists() and not self.pk:
            raise ValidationError("Only one admin user is allowed.")
        super().save(*args, **kwargs)


