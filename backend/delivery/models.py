from django.db import models

class Order(models.Model):
    customer_name = models.CharField(max_length=100)

    latitude = models.FloatField()
    longitude = models.FloatField()

    deadline = models.IntegerField()

    status = models.CharField(
        max_length=20,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)