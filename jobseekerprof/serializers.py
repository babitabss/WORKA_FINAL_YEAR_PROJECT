from rest_framework import serializers
from .models import JobSeekerProfile

class JobSeekerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobSeekerProfile     # which model
        fields = [
            'skills',
            'education',
            'experience',
            'resume'
            
            # NEW: Location fields
            'current_country',
            'current_city',
            'preferred_countries',
            'preferred_cities',
            
            # NEW: Contact fields
            'phone',
            'linkedin_url',
            'portfolio_url',
            
            # NEW: Work preferences
            'open_to_remote',
            'willing_to_relocate',
        ]
        