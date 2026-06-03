from django.db import models
from django.core.exceptions import ValidationError
from django.core import validators
from django.core.validators import RegexValidator



"""
def validate_id(value):
     validCivilID=False
     sum = 0
     arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
     if (value != None and len(value) != 12):
         validCivilID=False
     else:
         arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
         limit = 10
         for i in range(len(iarr)):
             sum = sum + int(value[i]) * int(arr[i])
             if i == limit:
                 break
         rm = sum % 11
         if (int(value[11]) == 11 - rm ):
                     validCivilID=True
         else:
                     validCivilID=False
     if(validCivilID):
          print("valid civilid")
     else:
          raise ValidationError("Invalid civilid Number .make sure it is alpha numberic")
          """


numeric = RegexValidator(r'^[1-9]{12}$', 'Only 12 numbers are allowed.')
# Create your models here.
class PatTest(models.Model):
    civil_id = models.CharField(max_length=12,primary_key=True)
    pat_name = models.CharField(max_length=50, blank=True, null=True)
    fam_name = models.CharField(max_length=20, blank=True, null=True)
    med_reg_no = models.CharField(max_length=7, blank=True, null=True)
    tel_no = models.CharField(max_length=20, blank=True, null=True)
    job_cd = models.CharField(max_length=5, blank=True, null=True)
    nat_cd = models.CharField(max_length=1, blank=True, null=True)
    birth_dt = models.DateField(blank=True, null=True)
    sex = models.CharField(max_length=1, blank=True, null=True)
    addr = models.CharField(max_length=50, blank=True, null=True)
    marital_sts = models.CharField(max_length=1, blank=True, null=True)
    blood_grp = models.CharField(max_length=2, blank=True, null=True)
    rh = models.CharField(max_length=1, blank=True, null=True)
    rel_name1 = models.CharField(max_length=30, blank=True, null=True)
    rel_tel1 = models.CharField(max_length=20, blank=True, null=True)
    rel_name2 = models.CharField(max_length=30, blank=True, null=True)
    rel_tel2 = models.CharField(max_length=20, blank=True, null=True)
    username = models.CharField(max_length=10, blank=True, null=True)
    timestamp = models.DateField(blank=True, null=True)
    bar_cd = models.CharField(max_length=12, blank=True, null=True)
    secret_pwd = models.CharField(max_length=10, blank=True, null=True)
    temp_pat = models.CharField(max_length=1, blank=True, null=True)
    pat_dist_cd = models.IntegerField(blank=True, null=True)
    clinic_cd = models.CharField(max_length=3, blank=True, null=True)
    region_cd = models.IntegerField(blank=True, null=True)
    rec_status = models.CharField(max_length=1, blank=True, null=True)
    pat_nat_cd = models.CharField(max_length=3, blank=True, null=True)
    select_flag = models.CharField(max_length=1, blank=True, null=True)
    printed_flag = models.IntegerField(blank=True, null=True)
    printed_date = models.DateField(blank=True, null=True)
    in_kwt = models.CharField(max_length=1, blank=True, null=True)
    cell_no = models.CharField(max_length=10, blank=True, null=True)
    pat_name_e = models.CharField(max_length=100, blank=True, null=True)
    active = models.CharField(max_length=1, blank=True, null=True)
    cid_expiry = models.DateField(blank=True, null=True)
    article_no = models.IntegerField(blank=True, null=True)
    file_no = models.CharField(max_length=15, blank=True, null=True)
    serial_no = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'pat_test'
    def clean(self):
         validCivilID=False
         sum = 0
         arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
         if (self.civil_id is not None and len(self.civil_id) != 12):
             validCivilID=False
         else:
             arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
             limit = 10
             for i in range(len(iarr)):
                 sum = sum + int(self.civil_id[i]) * int(arr[i])
                 if i == limit:
                     break
             rm = sum % 11
             if (int(id[11]) == 11 - rm ):
                         validCivilID=True
             else:
                         validCivilID=False
         if(validCivilID):
              print("valid civiliid")
         else:
              print("Invalid civilid Number .make sure it is alpha numberic")

class PatRecieve(models.Model):
    civil_id = models.CharField(max_length=12, blank=True, null=True,primary_key=True)
    pat_name = models.CharField(max_length=50, blank=True, null=True)
    fam_name = models.CharField(max_length=20, blank=True, null=True)
    med_reg_no = models.CharField(max_length=7, blank=True, null=True)
    tel_no = models.CharField(max_length=20, blank=True, null=True)
    job_cd = models.CharField(max_length=5, blank=True, null=True)
    nat_cd = models.CharField(max_length=1, blank=True, null=True)
    birth_dt = models.DateField(blank=True, null=True)
    sex = models.CharField(max_length=1, blank=True, null=True)
    addr = models.CharField(max_length=50, blank=True, null=True)
    marital_sts = models.CharField(max_length=1, blank=True, null=True)
    blood_grp = models.CharField(max_length=2, blank=True, null=True)
    rh = models.CharField(max_length=1, blank=True, null=True)
    rel_name1 = models.CharField(max_length=30, blank=True, null=True)
    rel_tel1 = models.CharField(max_length=20, blank=True, null=True)
    rel_name2 = models.CharField(max_length=30, blank=True, null=True)
    rel_tel2 = models.CharField(max_length=20, blank=True, null=True)
    username = models.CharField(max_length=10, blank=True, null=True)
    timestamp = models.DateField(blank=True, null=True)
    bar_cd = models.CharField(max_length=12, blank=True, null=True)
    secret_pwd = models.CharField(max_length=10, blank=True, null=True)
    temp_pat = models.CharField(max_length=1, blank=True, null=True)
    pat_dist_cd = models.IntegerField(blank=True, null=True)
    clinic_cd = models.CharField(max_length=3, blank=True, null=True)
    region_cd = models.IntegerField(blank=True, null=True)
    rec_status = models.CharField(max_length=1, blank=True, null=True)
    pat_nat_cd = models.CharField(max_length=3, blank=True, null=True)
    select_flag = models.CharField(max_length=1, blank=True, null=True)
    printed_flag = models.IntegerField(blank=True, null=True)
    printed_date = models.DateField(blank=True, null=True)
    in_kwt = models.CharField(max_length=1, blank=True, null=True)
    cell_no = models.CharField(max_length=10, blank=True, null=True)
    pat_name_e = models.CharField(max_length=100, blank=True, null=True)
    active = models.CharField(max_length=1, blank=True, null=True)
    cid_expiry = models.DateField(blank=True, null=True)
    article_no = models.IntegerField(blank=True, null=True)
    file_no = models.CharField(max_length=15, blank=True, null=True)
    serial_no = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'pat_recieve'
    def clean(self):
         validCivilID=False
         sum = 0
         arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
         if (self.civil_id is not None and len(self.civil_id) != 12):
             validCivilID=False
         else:
             arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
             limit = 10
             for i in range(len(iarr)):
                 sum = sum + int(self.civil_id[i]) * int(arr[i])
                 if i == limit:
                     break
             rm = sum % 11
             if (int(id[11]) == 11 - rm ):
                         validCivilID=True
             else:
                         validCivilID=False
         if(validCivilID):
              print("valid civiliid")
         else:
              print("Invalid civilid Number .make sure it is alpha numberic")
