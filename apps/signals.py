from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group
from .models import *

@receiver(post_save, sender=Gerente)
def create_user_for_profile_gerente(sender, instance, created, **kwargs):
    if created and not instance.user:
        # Split the name into first and last
        name_parts = instance.name.strip().split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        # Create the User
        username = instance.email
        password = "password123"  # Replace with a secure generator in production

        user = User.objects.create_user(
            username=username,
            email = username,
            first_name=first_name,
            last_name=last_name,
            password=password,
            is_staff=False,
        )

        # Add user to 'gerente' group
        group, _ = Group.objects.get_or_create(name='gerente')
        user.groups.add(group)

        # Link user to the Gerente instance
        instance.user = user
        instance.save()


@receiver(post_save, sender=Kandidatu)
def create_user_for_profile_kandidatu(sender, instance, created, **kwargs):
    if created and not instance.user:
        # Split the name into first and last
        name_parts = instance.name.strip().split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ''

        # Create the User
        username = instance.email
        password = "password123"  # Replace with a secure generator in production

        user = User.objects.create_user(
            username=username,
            email = username,
            first_name=first_name,
            last_name=last_name,
            password=password,
            is_staff=False,
        )

        # Add user to 'kandidatu' group
        group, _ = Group.objects.get_or_create(name='kandidatu')
        user.groups.add(group)

        # Link user to the Kandidatu instance
        instance.user = user
        instance.save()