"""Auto-create a Profile whenever a User is created."""
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        display_name = instance.email.split('@')[0] if instance.email else instance.username
        Profile.objects.create(user=instance, display_name=display_name)
