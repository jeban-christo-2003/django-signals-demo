import os
import django

# Tell Django where the settings file is
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "signal_demo.settings")

# Setup Django
django.setup()

# Now import models/signals
from django.contrib.auth.models import User
from myapp.models import Profile

print("\n--- Running Q1: Sync test ---")
u1 = User.objects.create(username="test1", email="t1@example.com")
print("Created user:", u1.username)
print("Profile created:", Profile.objects.get(user=u1))

print("\n--- Running Q2: Multiple users test ---")
for i in range(3):
    u = User.objects.create(username=f"user{i}", email=f"user{i}@example.com")
    print("User:", u.username, "| Profile:", Profile.objects.get(user=u))

print("\n--- Running Q3: Transaction rollback test ---")
from django.db import transaction
try:
    with transaction.atomic():
        u2 = User.objects.create(username="rollback_user", email="rb@example.com")
        raise ValueError("Forcing rollback")
except Exception as e:
    print("Exception:", e)

print("Profiles in DB:", Profile.objects.all())
