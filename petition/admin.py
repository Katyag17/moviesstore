from django.contrib import admin
from .models import Petition

class PetitionAdmin(admin.ModelAdmin):
    name = ['name']
    search_fields = ['name', 'count', 'creator,', 'date']
admin.site.register(Petition)