# apps/users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        RECRUITER = "recruiter", "Recruiter"
        CANDIDATE = "candidate", "Candidate"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CANDIDATE)
    phone_number = models.CharField(max_length=20, blank=True)
    company_name = models.CharField(max_length=255, blank=True, help_text="For recruiters")

    def is_recruiter(self):
        return self.role == self.Role.RECRUITER

    def is_candidate(self):
        return self.role == self.Role.CANDIDATE

    class Meta:
        db_table = 'users'
