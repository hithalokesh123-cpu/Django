from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50,default=None)
    #CGPA=models.FloatField()                 #delete the records
    marks=models.IntegerField(null=True)      #add the record for existing table is possible but, to set the default value, to populate the previous existing records.


class datatype(models.Model):
    #*------------------ Text field ----------------
    c1=models.CharField()            # to store short text
    c2=models.TextField()            # to store large text

    #*------------------ number field ----------------
    c3=models.IntegerField()              # to store whole number  #BigIntegerField() , #SmallIntegerField()
    c4=models.PositiveIntegerField()      # to have only the positive value
    c5=models.FloatField()                # to store decimal value
    c6=models.DecimalField(max_digits=5,decimal_places=2)  # to store precise decimal values

    #*------------------ Boolean value ----------------
    c7=models.BooleanField() 

    #*------------------email ----------------
    c8=models.EmailField()

    #*----------------- Date and Time ----------------
    c9=models.DateField()                     #only for date
    c10=models.TimeField()                    #only for time
    c11=models.DateTimeField()                #date and time    
    
    #*----------------- url ----------------
    c12=models.URLField()

    #*----------------- Files ----------------
    #c13=models.ImageField()
    #c14=models.FileField()