from django.contrib import admin
from .models import JobSeekerProfile

# Register your models here.
@admin.register(JobSeekerProfile)
class JobSeekerProfileAdmin(admin.ModelAdmin):
    list_display=[
        'user',
        'skills',
        'education',
        'current_city',
        'current_country',
        'open_to_remote',
        'willing_to_relocate',
    ]
    
    
    search_fields = [
        'user__username',
        'user__email',
        'current_city',
        'current_country',
    ]
    
    list_filter = [
        'open_to_remote',
        'willing_to_relocate',
        'current_country',
    ]
    
    readonly_fields = ['user']
    
    
