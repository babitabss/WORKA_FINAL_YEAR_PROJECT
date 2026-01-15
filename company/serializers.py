from rest_framework import serializers
from .models import Company

class CompanySerializer(serializers.ModelSerializer):
    # Show employer username (read-only, auto-filled)
    employer_username = serializers.CharField(
        source='employer.username',
        read_only=True
    )
    
    # Show verification status in user-friendly way
    verification_status = serializers.SerializerMethodField()
    
    # Show full location string
    full_location = serializers.SerializerMethodField()
    
    class Meta:
        model = Company
        fields = [
            'id',
            'employer',
            'employer_username',  # Extra: show who owns company
            
            # Basic info
            'name',
            'logo',
            'description',
            'website',
            
            # Contact
            'contact_email',
            'contact_phone',
            
            # Location
            'country',
            'city',
            'state_province',
            'address',
            'postal_code',
            'full_location',  # Extra: "Kathmandu, Bagmati, Nepal"
            
            # Company details
            'company_size',
            'industry',
            'offers_remote',
            
            # Status
            'is_verified',
            'verification_status',  # Extra: " Verified" or " Pending"
            
            # Timestamps
            'created_at',
            'updated_at',
        ]
        
        # These fields cannot be edited by user
        read_only_fields = [
            'id',
            'employer',  # Auto-set from logged-in user
            'is_verified',  # Only admin can verify
            'created_at',
            'updated_at',
        ]
    
    # Custom method: User-friendly verification status
    def get_verification_status(self, obj):
        """Show verification badge"""
        return "Verified" if obj.is_verified else " Pending Verification"
    
    # Custom method: Combine location into one string
    def get_full_location(self, obj):
        """Combine city, state, country into readable format"""
        parts = []
        
        if obj.city:
            parts.append(obj.city)
        if obj.state_province:
            parts.append(obj.state_province)
        if obj.country:
            parts.append(obj.country)
        
        return ", ".join(parts) if parts else "Location not specified"
    
    # Validation: Company name must be unique
    def validate_name(self, value):
        """Prevent duplicate company names"""
        # Get current instance (if updating)
        instance = self.instance
        
        # Check if another company has this name
        query = Company.objects.filter(name=value)
        
        # If updating, exclude current company from check
        if instance:
            query = query.exclude(pk=instance.pk)
        
        if query.exists():
            raise serializers.ValidationError(
                "A company with this name already exists."
            )
        
        return value
    
    # Validation: Require country and city together
    def validate(self, attrs):
        """
        Custom validation for location fields
        Country and city should be provided together
        """
        country = attrs.get('country', None)
        city = attrs.get('city', None)
        
        # If creating new company
        if not self.instance:
            if not country or not city:
                raise serializers.ValidationError(
                    "Both country and city are required."
                )
        
        return attrs
