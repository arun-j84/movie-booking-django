from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Show, Seat

@receiver(post_save, sender=Show)
def create_seats(sender, instance, created, **kwargs):
    if created:
        rows = ['A','B','C','D','E','F','G','H','I','J']
        for row in rows:
            for num in range(1, 11):
                Seat.objects.create(
                    show=instance,
                    seat_number=f"{row}{num}"
                )
