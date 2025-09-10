from django.contrib import admin

# Register your models here.
from . models import artwork

@admin.register(artwork)
class artworkadmin(admin.ModelAdmin):
    list_display =('id','title','owner','created_at')
    search_fields = ('tilte', '__owner_username')