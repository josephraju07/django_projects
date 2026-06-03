from django.shortcuts import render
from fbvApp.models import Test
from fbvApp.serializers import TestSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
# Create your views here.
@api_view(['GET','POST'])
def test_list(request):
    if request.method=='GET':
        test=Test.objects.all()
        serializer=TestSerializer(test,many=True)
        return Response(serializer.data)

    elif request.method=='POST':
        serializer=TestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def test_post(request):
        test=Test.objects.filter(civil_id=request.data['civil_id'])
        serializer=TestSerializer(test,many=True)
        return Response(serializer.data)



@api_view(['GET','PUT','DELETE'])
def test_detail(request,pk):
    try:
        test=Test.objects.get(pk=pk)
    except   test.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method =='GET':
        serializer=TestSerializer(test)
        return Response(serializer.data)

    elif  request.method =='PUT':
        serializer=TestSerializer(test,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    elif request.method =='DELETE':
        test.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
