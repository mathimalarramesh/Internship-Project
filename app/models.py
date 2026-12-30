# from django.db import models

# # Create your models here.

# class menu(models.Model):
#     menu_name = models.CharField(max_length=100)
#     menu_price = models.IntegerField()
#     menu_desc = models.TextField()
#     menu_image = models.ImageField()
#     menu_email = models.EmailField()
#     menu_date = models.DateTimeField()
#     menu_number = models.BigIntegerField()


from django.db import models

# Create your models here.

class menu(models.Model):
    menu_name = models.CharField(max_length=100)
    menu_price = models.IntegerField()
    menu_desc = models.TextField()
    menu_image = models.ImageField()

    def __str__(self):
        return self.menu_name


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('delivered', 'Delivered'),
    ]
    product = models.ForeignKey(menu, on_delete=models.CASCADE)
    order_email = models.EmailField()
    order_number = models.BigIntegerField()
    order_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.product.menu_name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name