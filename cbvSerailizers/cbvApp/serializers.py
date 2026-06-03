from rest_framework import serializers
from cbvApp.models import Test

class TestSerializer(serializers.ModelSerializer):
    class Meta:
        model=Test
        #fields=['civil_id','name','age']
        fields='__all__'



class TestpostSerializer(serializers.ModelSerializer):
    class Meta:
        model=Test
        fields=['civil_id','name','age']
        #fields='__all__'
