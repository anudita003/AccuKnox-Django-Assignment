from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def q3_signal(sender, instance, created, **kwargs):

    exists = TestModel.objects.filter(id=instance.id).exists()

    print("Object visible inside signal:", exists)