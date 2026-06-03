"""
from django.http import HttpResponseForbidden
class FilterHostMiddleware(object):
    def __init__(self, process_request):
        self.process_request = process_request
    def __call__(self, request):
        response = self.process_request(request)
        return response
    def process_request(self, request):
        allowed_hosts = ['127.0.0.1', 'localhost','10.70.16.44','172.20.29.92']  # specify complete host names here
        host = request.META.get('HTTP_HOST')

        if host not in allowed_hosts:
            raise HttpResponseForbidden

        return None
"""
"""
from django.conf import settings
from django import http

class BlockedIpMiddleware(object):
    def __init__(self, process_request):
        self.process_request = process_request
    def __call__(self, request):
        response = self.process_request(request)
        return response
    def process_request(self, request):
        if request.META['REMOTE_ADDR'] in settings.BLOCKED_IPS:
            return http.HttpResponseForbidden('<h1>Forbidden</h1>')
        return None
"""
"""
        def __init__(self, process_request):
            self.process_request = process_request
        def __call__(self, request):
            response = self.process_request(request)
            return response
"""


from django.conf import settings
from django import http
from django.core.exceptions import PermissionDenied
import pdb
class FilterIPMiddleware(object):
    allowed_ips = ['172.20.28.104','10.70.16.44',]

    def __init__(self, get_response):
            self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_request(self, request):
        #x_forwarded_for=request.META.get('HTTP_X_FORWADE_FOR')
        ip=request.META.get('HTTP_X_FORWADE_FOR')
        print(ip)
        #ip = request.META.get('REMOTE_ADDR')
        if ip not in allowed_ips:
            raise PermissionDenied

            return None
