from django.db import models

from django.db import models
from django.contrib.auth.models import User
from items.models import Item

class Trade(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('accepted', 'Accepté'),
        ('rejected', 'Refusé'),
    ]

    item_requested = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="requested_item")
    item_offered = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="offered_item")

    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name="trade_requests")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="trade_received")

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.requester} veut échanger avec {self.owner}"
