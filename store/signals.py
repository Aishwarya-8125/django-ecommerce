from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order


@receiver(post_save, sender=Order)
def reduce_stock_after_order(sender, instance, created, **kwargs):

    # Only run when order becomes Completed
    if instance.status == "Completed":

        for item in instance.items.all():

            product = item.product

            # Prevent negative stock
            if product.stock >= item.quantity:
                product.stock -= item.quantity
                product.save()
