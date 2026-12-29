from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50,default=None)
    #CGPA=models.FloatField()                 #delete the records
    marks=models.IntegerField(null=True)      #add the record for existing table is possible but, to set the default value, to populate the previous existing records.
