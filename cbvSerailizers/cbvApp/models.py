from django.db import models

# Create your models here.
class Test(models.Model):
    civil_id = models.CharField(primary_key=True, max_length=12)
    name = models.CharField(max_length=20, blank=True, null=True)
    age = models.FloatField(blank=True, null=True)
    dob = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'test'
