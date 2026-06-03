from rest_framework import serializers
from .models import PatTest,PatRecieve
#import re



class PatSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatTest
        #civil_id = serializers.CharField()
        #fields=['civil_id', 'pat_name', 'fam_name','sex','pat_name_e','article_no']
        fields='__all__'
    def create(self, validated_data):
        return PatTest.objects.create(**validated_data)

    def validate(self,data):
          civilid= data.get('civil_id')
          validCivilID=False
          sum = 0
          arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
          if (civilid != None and len(civilid) != 12):
              validCivilID=False
          else:
              arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
              limit = 10
              for i in range(len(arr)):
                  sum = sum + int(civilid[i]) * int(arr[i])
                  if i == limit:
                      break
              rm = sum % 11
              if (int(civilid[11]) == 11 - rm ):
                          validCivilID=True
                          print("valid civiliid")
              else:
                          validCivilID=False
                          print("not valid civiliid")
          if(validCivilID):
               return print("entered valid civil_id")
          else:
               raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")




"""
def isCivilNumberValid(self,data):
    validCivilID=False
    sum = 0
    arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
    if (data != None and len(data) != 12):
        validCivilID=False
    else:
        arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
        limit = 10
        for i in range(len(iarr)):
            sum = sum + int(data[i]) * int(arr[i])
            if i == limit:
                break
        rm = sum % 11
        if (int(data[11]) == 11 - rm ):
                    validCivilID=True
        else:
                    validCivilID=False
    if(validCivilID):
         raise serializers.Validation("The civilid Number is valid")
    else:
         raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")


def validate_id(self,value):
     id=value.get('id')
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
          raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")

"""

"""
class PatSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatTest
        fields='__all__'

    def validate_civil_id(self,civil_id):
        print("valid_civli_id")
        if(re.match("^[1-9]{12}$",civil_id)==None):
            raise serializers.ValidationError("Invalid civili_id")
        return civil_id
"""
"""

class PatrecieveSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatRecieve
        fields='__all__'
"""

"""
class PatrecieveSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatRecieve
        fields='__all__'
    def validate_id(self,id):
         validCivilID=False
         sum = 0
         arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
         if (id != None and len(id) != 12):
             validCivilID=False
         else:
             arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
             limit = 10
             for i in range(len(iarr)):
                 sum = sum + int(id[i]) * int(arr[i])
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
              raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")


"""
"""

    def validate_civilNumber(self,id):
        print("validate_civilidnumber")
        if(re.match("^[1-9]*$",)==None):
            raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")
        return flightNumber

    def validate(self,data):
        print("validate")
        print(data)
        return data

"""

class PatrecieveSerializer(serializers.ModelSerializer):
    class Meta:
        model=PatRecieve
        #civil_id = serializers.CharField(validators=[validate_civilid])
        #fields=['civil_id', 'pat_name', 'fam_name','sex','pat_name_e','article_no']
        fields='__all__'
    def create(self, validated_data):
        return PatRecieve.objects.create(**validated_data)

    def validate(self,data):
          civilid= data.get('civil_id')
          validCivilID=False
          sum = 0
          arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
          if (civilid != None and len(civilid) != 12):
              validCivilID=False
          else:
              arr = [ 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2 ]
              limit = 10
              for i in range(len(arr)):
                  sum = sum + int(civilid[i]) * int(arr[i])
                  if i == limit:
                      break
              rm = sum % 11
              if (int(civilid[11]) == 11 - rm ):
                          validCivilID=True
                          print("valid civiliid")
              else:
                          validCivilID=False
                          print("not valid civiliid")
          if(validCivilID):
                return print("entered valid civil_id")
          else:
               raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")

"""
    def validate(self,value):
         #id=value.get('id')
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
              raise serializers.ValidationError("Invalid civilid Number .make sure it is alpha numberic")
"""
