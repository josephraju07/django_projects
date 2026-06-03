from django.shortcuts import render
from patApp.models import PatTest,PatRecieve
from patApp.serializers import PatSerializer,PatrecieveSerializer
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer,TemplateHTMLRenderer, BrowsableAPIRenderer
from patApp.renderers import CustomBrowsableAPIRenderer
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser
from rest_framework.authentication import BasicAuthentication
from rest_framework.parsers import JSONParser
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.decorators import api_view
import requests,json
from django.http import Http404,JsonResponse
from rest_framework.permissions import IsAuthenticated
import io
from django.core import serializers
#from rest_framework.throttling import PostAnononymousRateThrottle,GetAnononymousRateThrottle, PostUserRateThrottle, GetUserRateThrottle
from rest_framework.decorators import api_view, throttle_classes
from rest_framework import throttling
from rest_framework.throttling import AnonRateThrottle,UserRateThrottle
# Create your views here.
from rest_framework import generics, renderers
from rest_framework import viewsets

class PostAnononymousRateThrottle(throttling.AnonRateThrottle):
    scope = 'post_anon'
    def allow_request(self, request, view):
        if request.method == "GET":
            return True
        return super().allow_request(request, view)

class GetAnononymousRateThrottle(throttling.AnonRateThrottle):
    scope = 'get_anon'
    def allow_request(self, request, view):
        if request.method == "POST":
            return True
        return super().allow_request(request, view)

class PostUserRateThrottle(throttling.UserRateThrottle):
    scope = 'post_user'
    def allow_request(self, request, view):
        if request.method == "GET":
            return True
        return super().allow_request(request, view)

class GetUserRateThrottle(throttling.UserRateThrottle):
    scope = 'get_user'
    def allow_request(self, request, view):
        if request.method == "POST":
            return True
        return super().allow_request(request, view)

"""  **for filtering query based on condition we apply**
class pat_get_details(APIView):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    renderer_classes = [renderers.JSONRenderer, CustomBrowsableAPIRenderer]

    def get(self,request):
        test=PatTest.objects.filter(article_no='18')
        serializer=PatSerializer(test,many=True)
        return Response(serializer.data)
"""
class pat_get_all_details(APIView):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    renderer_classes = [renderers.JSONRenderer, CustomBrowsableAPIRenderer]

    def get(self,request):
        #test=self.get_objects(pk)
        #civil_id = '284080808444'
        #test=PatTest.objects.filter(civil_id=request.data['civil_id'])
        #payload={'civil_id':'280062902703'}
        test=PatTest.objects.all()
        serializer=PatSerializer(test,many=True)
        return Response(serializer.data)



class pat_get_details(APIView):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    renderer_classes = [renderers.JSONRenderer, CustomBrowsableAPIRenderer]

    def get(self,request):
        #test=self.get_objects(pk)
        #civil_id = '284080808444'
        #test=PatTest.objects.filter(civil_id=request.data['civil_id'])
        #payload={'civil_id':'280062902703'}
        test=PatTest.objects.filter(civil_id='284080808444')
        serializer=PatSerializer(test,many=True)
        return Response(serializer.data)


#@api_view(['POST'])
#def pat_post(request):
class pat_post(APIView):

        authentication_classes=[BasicAuthentication]
        permission_classes=[IsAuthenticated]
        renderer_classes = [renderers.JSONRenderer, CustomBrowsableAPIRenderer]
        def post(self,request):
            test=PatTest.objects.filter(civil_id=request.data['civil_id'])
            serializer=PatSerializer(test,many=True)
            return Response(serializer.data)

class pat_details(APIView):
    throttle_classes = [PostAnononymousRateThrottle,GetAnononymousRateThrottle, PostUserRateThrottle, GetUserRateThrottle ]
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    #renderer_classes =( BrowsableAPIRenderer, JSONRenderer, )

    def get_objects(self,pk):
        try:
            return PatTest.objects.get(pk=pk)
        except PatTest.DoesNotExist:
            raise Http404

    def get(self,request,pk):
        test=self.get_objects(pk)
        serializer=PatSerializer(test)
        return Response(serializer.data)
    def post(self,request,pk):
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class pat_recieve_get(APIView):
    #renderer_classes = [renderers.JSONRenderer]
     authentication_classes=[BasicAuthentication]
     permission_classes=[IsAuthenticated]
     def get(self,request):
        url='http://localhost:8000/patients/pat_get_all'
        payload={'civil_id':'280062902703'}
        res=requests.get(url=url,params=payload)
        #res=requests.get("http://localhost:8000/patients/24080808444")
        #data_url=json.loads(res.text)
        data_url=res.text
        print(res.url)
        #data_url=res.json()['res']
        serializer=PatrecieveSerializer(data=data_url)
        serializer.is_valid()
        return Response(serializer.data)

"""
class pat_recieve(APIView):
    #renderer_classes = [renderers.JSONRenderer]

    def get(self,request):
        res=requests.get("http://localhost:8000/patients/284080808444")
        data_url=json.loads(res.text)
        serializer=PatrecieveSerializer(data=data_url)
        serializer.is_valid()
        return Response(serializer.data)


    def post(self,request):
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
class pat_recieve(APIView):
    #renderer_classes = [renderers.JSONRenderer]
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        url='http://localhost:8000/patients/pat_get'
        payload={'civil_id':'280062902703'}
        res=requests.get(url=url,params=payload)
        #data_url=json.loads(res.text)
        #print(res.text)
        #serializer=PatrecieveSerializer(data=data_url)
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



class pat_details_auth(APIView):
    #throttle_classes = [PostAnononymousRateThrottle,
     #GetAnononymousRateThrottle, PostUserRateThrottle, GetUserRateThrottle ]
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    renderer_classes = [renderers.JSONRenderer, CustomBrowsableAPIRenderer]
    #params={'cvili_id':'284080808444'}

    def post(self,request):
        test=PatRecieve.objects.filter(civil_id=request.data['civil_id'])
        serializer=PatrecieveSerializer(test,many=True)
        return Response(serializer.data)
    """
    def get_objects(self,pk):
        try:
            return PatTest.objects.get(pk=pk)
        except PatTest.DoesNotExist:
            raise Http404

    def get(self,request,pk):
        test=self.get_objects(pk)
        serializer=PatSerializer(test)
        return Response(serializer.data)
    def post(self,request,pk):
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
class pat_details_adminauth(APIView):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAdminUser]
    #renderer_classes =( BrowsableAPIRenderer, JSONRenderer, )
    def get_objects(self,pk):
        try:
            return PatTest.objects.get(pk=pk)
        except PatTest.DoesNotExist:
            raise Http404

    def get(self,request,pk):
        test=self.get_objects(pk)
        serializer=PatSerializer(test)
        return Response(serializer.data)
    def post(self,request,pk):
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

"""
class pat_recieve_get(APIView):
    #permission_classes = [IsAuthenticated]
    #serializer_class=serializer.PatrecieveSerializer

    def get(self,request):
        #if 'civil_id' in request.GET:
            #civil_id=request.GET['civil_id']
            #url='http://localhost:8000/patients/%s' % civil_id
            url='http://localhost:8000/patients/284080808444'
            res=requests.get(url)
            pat_data=res.json()
            return Response(pat_data)
"""


"""
class pat_filters(APIView):
    #renderer_classes =[renderers.JSONRenderer]
    def get_objects(self,pk):
        try:
            return PatTest.objects.get(pk=pk)
        except PatTest.DoesNotExist:
            raise Http404

    def get(self,request,pk):
        test=self.get_objects(pk)
        serializer=PatSerializer(test)
        filter_fields = ('civil_id', 'pat_name' ,'fam_name' ,'nat_cd' ,'birth_dt' ,'sex')
        return Response(serializer.data)
    def post(self,request):
        serializer=PatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
"""
class pat_recieve(APIView):
    permission_classes = [IsAuthenticated]
    #serializer_class=serializer.PatrecieveSerializer

    def get(self,request,pk):
        if 'civil_id' in request.GET:
            civil_id=request.GET['civil_id']
            url='http://localhost:8000/patients/%s' % civil_id
            res=requests.get(url)
            pat_data=response.json()
            return Response(request,{"pat_data":pat_data})

    def post(self,request,pk):
        serializer_class=serializer.PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
"""
class pat_recieve(APIView):
    #renderer_classes = [renderers.JSONRenderer]
    permission_classes = [IsAuthenticated]
    #def get_objects(self,pk):
        #try:
    pat_data={}
    if 'civil_id' in request.GET:
        civil_id=request.GET['civil_id']
        url='http://localhost:8000/patients/%s' % civil_id
        res=requests.get(url)
        pat_data=response.json()
            #data = json.loads(res.text)
            #data_url=res.json()
                #data=json.dumps(pat_data)
        data = serializers.serialize('json', PatRecieve.objects.create(**pat_data))
        print(data)
            #return PatRecieve.objects.create(**data)
        #except PatRecieve.DoesNotExist:
            #raise Http404
    #def post(self,request):
        #ip_address=request.META.get('HTTP_X_FORWADE_FOR', '')

            #print(data)
        #return render(request,{'pat_data':pat_data})
        #json_data=res.body
        #stream=io.BytesIO(pat_data)
        #data=JSONParser().parse(stream)
        #serializer=PatrecieveSerializer(python_data)
    def get(self,request,pk):
        test=self.get_objects(pk)
        serializer=PatrecieveSerializer(data)
        serializer.is_valid()
        return Response(serializer.data)
    def post(self,request,pk):
        serializer=PatrecieveSerializer(data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
"""
@api_view(['GET','POST'])
def pat_recieve(request,pk):
    global test,data
    pat_data={}
    if 'civil_id' in request.GET:
        civil_id=request.GET['civil_id']
        url='http://localhost:8000/patients/%s' % civil_id
        res=requests.get(url)
        pat_data=response.json()
            #data = json.loads(res.text)
            #data_url=res.json()
                #data=json.dumps(pat_data)
        data = serializers.serialize('json', PatRecieve.objects.create(**pat_data))
        print(data)
            #data = json.loads(res.text)
            #data_url=res.json()
        #data=json.dumps(pat_data)
        #return(data)
        #test=PatRecieve.objects.create(**data)
        #serializer=PatrecieveSerializer(test)
    #except   test.DoesNotExist:
        #return (data)

    if request.method =='GET':
        serializer=PatrecieveSerializer(data=data)
        return Response(serializer.data)

    elif request.method =='POST':
           serializer=PatrecieveSerializer(data=data)
           if serializer.is_valid():
              serializer.save()
              return Response(serializer.data,status=status.HTTP_201_CREATED)
           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

"""
"""
class pat_recieve(APIView):

    response=requests.get("http://localhost:8000/patients/284080808444")
    data_url=json.loads(res.text)

    def post(self,request):
        serializer=PatrecieveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
"""
"""
@api_view(['GET','POST'])
def pat_details(request,pk):

    try:
        test=PatTest.objects.get(pk=pk)
    except   test.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method =='GET':
        serializer=PatSerializer(test)
        return Response(serializer.data)

    elif request.method=='POST':
        serializer=PatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST'])
def pat_details(request,val):
    test= PatTest.objects.all
    if request.method =='GET':
        serializer=PatSerializer(test)
        return Response(serializer.data)

    elif request.method=='POST':
        serializer=PatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','POST'])
def pat_recieve(request,pk):
        #try:
        res=requests.get("http://localhost:8000/patients/284080808333")
        data_url=json.loads(res.text)
        print(data_url)
        #except   data_url.DoesNotExist:
        #    return Response(status=status.HTTP_404_NOT_FOUND)
        #url="http://localhost:8000/patients/<int:pk>"
        #res=requests.get(url)
        if request.method =='GET':
            serializer=PatrecieveSerializer(data=data_url)
            serializer.is_valid()
            return Response(serializer.data)
        #response_data = requests.get("http://localhost:8000/patients/<int:pk>")
        #test=json.loads(response_data)

        #print(data)
        #serializer=PatrecieveSerializer(data,many=True)
        #return Response(serializer.data)
        elif request.method=='POST':
            serializer=PatrecieveSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


from django.shortcuts import render
from patApp.models import PatTest,PatRecieve
from patApp.serializers import PatSerializer,PatrecieveSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import generics,mixins
#from rest_framework.decorators import api_view
from rest_framework import status
#from rest_framework.permissions import IsAuthenticated,DjangoModelPermissions
# Create your views here.

class pat_list(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset= PatTest.objects.all()
    serializer_class=PatSerializer

    def get(self,request):
        return self.list(request)

    def post(self,request):
        return self.create(request)

class pat_recieve(mixins.RetrieveModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset= PatTest.objects.all()
    serializer_class=PatrecieveSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk)

    def post(self,request,pk):

        return self.create(request,pk)


class pat_details(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset= PatTest.objects.all()
    serializer_class=PatSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk)

    def put(self,request,pk):
        return self.update(request,pk)

    def delete(self,request,pk):
        return self.destroy(request,pk)

"""
"""


class PatViewSet(viewsets.ModelViewSet):
    queryset=PatTest.objects.all()
    serializer_class=PatSerializer
"""
