from django.contrib import admin
from django.contrib.admin import AdminSite
from django.utils.translation import ugettext_lazy
# Register your models here.

class MyAdminSite(AdminSite):
    site_title = ugettext_lazy('My MOH Site')

    site_header = ugettext_lazy('MOH administration')

    index_title = ugettext_lazy('my api')

my_admin_site=MyAdminSite()


#my_admin_site.register(Titles)
