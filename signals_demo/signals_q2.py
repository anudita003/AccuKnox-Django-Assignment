import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def q2_signal(sender, instance, created, **kwargs):
    print("Signal Thread ID:", threading.get_ident())