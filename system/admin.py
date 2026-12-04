from django.contrib import admin
from .models import *

admin.site.register(Patient)
admin.site.register(Staff)
admin.site.register(Ward)
admin.site.register(Bed)
admin.site.register(Admission)
admin.site.register(Bill)
admin.site.register(Discharge)
