from django.db import models

# Create your models here.



class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_image = models.ImageField(upload_to='images')
    product_name = models.CharField(max_length=100)
    product_desc = models.TextField()
    product_price = models.IntegerField(default=0)
    product_quantity = models.IntegerField(default=1)

    def __str__(self):
        return self.product_name


class OrderList(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_image = models.ImageField(upload_to='images')
    product_name = models.CharField(max_length=100)
    product_desc = models.TextField()
    product_price = models.CharField(max_length=3000)
    product_quantity = models.CharField(max_length=300)

    def __str__(self):
        return self.product_name



