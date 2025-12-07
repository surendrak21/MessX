from django.db import models
from django.contrib.auth.models import User


class ExtraItem(models.Model):
    MEAL_CHOICES = [
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    meal_type = models.CharField(max_length=10, choices=MEAL_CHOICES)
    is_active = models.BooleanField(default=True)  # manager off/on kar sakta hai

    def __str__(self):
        return f"{self.name} ({self.meal_type})"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(ExtraItem, on_delete=models.CASCADE)
    date = models.DateField()              # jis din ka meal hai
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.item.name} x {self.quantity} on {self.date}"
