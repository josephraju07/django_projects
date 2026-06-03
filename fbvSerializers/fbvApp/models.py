from django.db import models

# Create your models here.
#class Student(models.Model):
#    id=models.IntegerField(primary_key=True)
#    name=models.CharField(max_length=20)
#    score=models.DecimalField(max_digits=10,decimal_places=3)

#    def __str__(self):
#        return self.id+self.name+self.score

class Test(models.Model):
    civil_id = models.CharField(primary_key=True, max_length=12)
    name = models.CharField(max_length=20, blank=True, null=True)
    age = models.FloatField(blank=True, null=True)
    dob = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'view_test'
