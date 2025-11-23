# apps/candidates/models.py
from django.db import models
from django.conf import settings

def resume_upload_path(instance, filename):
    return f"resumes/user_{instance.user.id}/{filename}"

class CandidateProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='candidate_profile')
    headline = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    experience_years = models.IntegerField(default=0)
    education_level = models.CharField(max_length=100, blank=True)
    skills = models.JSONField(default=list, blank=True)
    resume = models.FileField(upload_to=resume_upload_path, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
