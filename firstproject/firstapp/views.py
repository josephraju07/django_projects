from django.shortcuts import render
from django.http import JsonResponse
from firstapp.models import Table2, Blocklist
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser
from rest_framework.permissions import BasePermission
from rest_framework.authentication import BasicAuthentication
#from ipaddr import client_ip
#from rest_framework.throttling import UserRateThrottle
# Create your views here.
"""
class SafelistPermission(permissions.BasePermission):

    #Ensure the request's IP address is on the safe list configured in Django settings.


    def has_permission(self, request, view):

        remote_addr = request.META['REMOTE_ADDR']
        print(remote_addr)
        for valid_ip in settings.REST_SAFE_LIST_IPS:
            if remote_addr == valid_ip or remote_addr.startswith(valid_ip):
                return True

        return False
"""
"""
class BlocklistPermission(permissions.BasePermission):
    permission_classes=[BasePermission]

    #Global permission check for blocked IPs.


    def has_permission(self, request, view):
        ip_addr = request.META['REMOTE_ADDR']
        blocked = Blocklist.objects.filter(ip_addr=ip_addr).exists()
        return not blocked

"""
def employeeView(request):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    #g = GeoIP()
    #client_ip = request.META['REMOTE_ADDR']
    #client_ip = request.META()
    #ipaddr = client_ip(request)
    #lat,long = g.lat_lon(client_ip)
    #print(ipaddr)
    emp={
    'id':'123567',
    'name':'john_hgfhghg',
    'sal':10000000,
    }

    #data=Employee.objects.all()
    #response={'employees':list(data.values('name','sal'))}

    return JsonResponse(emp)

def table2View(request):
    #client_ip = request.META['REMOTE_ADDR']
    #lat,long = g.lat_lon(client_ip)
    #print(client_ip)
    data=Table2.objects.all()
    response={'table2':list(data.values('s_name','s_addr'))}
    return JsonResponse(response)
"""
class BurstRateThrottle(UserRateThrottle):
    scope = 'burst'

class SustainedRateThrottle(UserRateThrottle):
    scope = 'sustained'
"""
