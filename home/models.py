from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254)
    department_name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)  # only auto_now_add
    updated_at = models.DateTimeField(auto_now=True)      # only auto_now

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
