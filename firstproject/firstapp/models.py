from django.db import models

# Create your models here.
#class Employee(models.Model):
#    id=models.IntegerField(primary_key=True)
#    name=models.CharField(max_length=20)
#    sal=models.DecimalField(max_digits=10,decimal_places=3)

#    def __str__(self):
#        return self.id+self.name+self.sal
class Table2(models.Model):
    s_id = models.FloatField(blank=True, null=True)
    s_name = models.CharField(max_length=20, blank=True, null=True)
    s_addr = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'table2'

class Blocklist(models.Model):
    ip_addr = models.GenericIPAddressField()
