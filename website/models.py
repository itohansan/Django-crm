from django.db import models

class Customer(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)

    email = models.EmailField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    address = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=50, blank=True)
    zipcode = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"