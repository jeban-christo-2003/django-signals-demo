from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from myapp.models import Profile

# This runs whenever a new User is created
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:  # only create profile on first creation
        Profile.objects.create(user=instance)
        print(f"✅ Profile created for {instance.username}")

# This runs whenever an existing User is saved
@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    if hasattr(instance, "profile"):  
        instance.profile.save()
        print(f"💾 Profile saved for {instance.username}")
