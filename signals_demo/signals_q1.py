print("SIGNALS FILE LOADED")


import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def my_signal(sender, instance, created, **kwargs):
    print("Signal Started")

    time.sleep(5)

    print("Signal Finished")