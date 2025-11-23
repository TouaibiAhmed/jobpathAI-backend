# apps/candidates/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import CandidateProfile

User = settings.AUTH_USER_MODEL

from django.apps import apps
UserModel = apps.get_model('users', 'User')

@receiver(post_save, sender=UserModel)
def create_candidate_profile(sender, instance, created, **kwargs):
    if created and instance.role == instance.Role.CANDIDATE:
        CandidateProfile.objects.create(user=instance)
