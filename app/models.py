from django.db import models

# Create your models here.
class User(models.Model):
    Firstname= models.CharField(max_length=50)
    Lastname=models.CharField(max_length=50)
    Email=models.EmailField(max_length=50)
    Contact=models.CharField(max_length=50)
    Password=models.CharField(max_length=50)
#create ayush tabel in Database
class Ayush(models.Model):
    name=models.CharField(max_length=100)
    solution=models.CharField(max_length=100)
#create Items tabel in Database 
class Item(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    gst = models.DecimalField(max_digits=5, decimal_places=2, default=0)  # store percentage (e.g. 18.00)
    created_at = models.DateTimeField(auto_now_add=True)

    # class Meta:
    #     ordering = ['-created_at']
    #     verbose_name = "Item"
    #     verbose_name_plural = "Items"

    def __str__(self):
        return self.name
