from django.db import models

# Create your models here.
class Employee(models.Model):
    ename=models.CharField(max_length=30,default='None')
    sal=models.IntegerField(default=0)
    dept=models.CharField(max_length=50,default='None')
    phn=models.IntegerField(null=True)