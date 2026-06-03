from django.shortcuts import render
from cbvAppnew.models import Test
from cbvAppnew.serializers import TestSerializer,TestpostSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
# Create your views here.

from rest_framework import generics,mixins
from rest_framework import viewsets

"""
class TestviewSet(viewsets.ModelViewSet):
    queryset= Test.objects.all()
    serializer_class=TestSerializer



"""
class Test_list(generics.ListCreateAPIView):
    queryset= Test.objects.all()
    serializer_class=TestSerializer
"""
class Test_details(generics.RetrieveUpdateDestroyAPIView):
    queryset= Test.objects.all()
    serializer_class=TestSerializer

class Test_post(APIView):

    def get(self,request):
        test=Test.objects.all()
        serializer=TestpostSerializer(test,many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer=TestpostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""

"""
class Test_list(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset= Test.objects.all()
    serializer_class=TestSerializer

    def get(self,request):
        return self.list(request)

    def post(self,request):
        return self.create(request)

class Test_details(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset= Test.objects.all()
    serializer_class=TestSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk)

    def put(self,request,pk):
        return self.update(request,pk)

    def delete(self,request,pk):
        return self.destroy(request,pk)
"""

"""
class Test_list(APIView):

    def get(self,request):
        test=Test.objects.all()
        serializer=TestSerializer(test,many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer=TestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class Test_details(APIView):

    def get_objects(self,pk):
        try:
            return Test.objects.get(pk=pk)
        except Test.DoesNotExist:
            raise Http404

    def get(self,request,pk):
        test=self.get_object(pk)
        serializer=TestSerializer(test)
        return Response(serializer.data)

    def put(self,request,pk):
        test=self.get_object(pk)
        serializer=TestSerializer(test,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        test=self.get_object(pk)
        test.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""
