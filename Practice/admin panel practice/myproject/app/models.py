from django.db import models

# Create your models here.
class Dog(models.Model):
    name=models.CharField(max_length=20)
    weight=models.DecimalField(max_digits=3,decimal_places=1)
    gender=models.CharField(choices=[
        ('M','Male'),
        ('F','Female')
    ])
    