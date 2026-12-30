from django.db import models

# Create your models here
class nothing(models.Model):
    name=models.CharField(max_length=50)
    age=models.PositiveIntegerField(max_length=2)
    class gen(models.TextChoices):
        male='M','Male'
        female='F','Female'
    gender=models.CharField(choices=gen.choices)

    #* 2nd way of defing the choices
    #gender=models.CharField(choices=[
        #('M','Male'),
        #('F','Female')])