from django.db import models
from users.models import CustomUser

# Create your models here.
class Company(models.Model):
    # One employer manages one company
    # OneToOne ensures one user = one company only
    employer = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name = 'company')  # Access: user.company
    name = models.CharField(max_length=100, help_text='Official company name')
    logo = models.ImageField(upload_to='company_logos/', blank=True, null= True, help_text="Company logo (PNG, JPG)")
    description = models.TextField(blank= True, help_text= "About the company, culture, mission")
    location = models.CharField(max_length=300, blank=True, help_text= "City, Country or full address")
    website = models.URLField(blank=False, help_text="Official website URL")
    contact_email = models.EmailField(blank=True, help_text="Public contact email")
    contact_phone = models.CharField(max_length=20, blank=True, help_text= "public contact number")
    
    
     # ===== GLOBAL LOCATION SYSTEM =====
    
    # Country (REQUIRED - most important for global filtering)
    country = models.CharField(
        max_length=100,
        blank=True, null= True,
        help_text="Country (e.g., Nepal, USA, India, UK)"
    )
    
    # City (REQUIRED - second most important)
    city = models.CharField(
        max_length=100,
        blank=True, null= True,
        help_text="City (e.g., Kathmandu, New York, London)"
    )
    
    # State/Province (OPTIONAL - not all countries use this)
    state_province = models.CharField(
        max_length=100,
        blank=True,
        help_text="State/Province (e.g., California, Bagmati)"
    )
    
    # Full address (OPTIONAL - detailed location)
    address = models.TextField(
        blank=True,
        help_text="Street address, building, area"
    )
    
    # Postal/ZIP code
    postal_code = models.CharField(
        max_length=20,
        blank=True,
        help_text="ZIP/Postal code"
    )
    
    
    # Company size (small, medium, large)
    COMPANY_SIZE_CHOICES = [
        ('1-10', '1-10 employees'),
        ('11-50', '11-50 employees'),
        ('51-200', '201-500 employee'),
        ('201-500', '201-500 employees'),
        ('501+', '501+ employees'),
    ]
    
    company_size = models.CharField(
        max_length=10, 
        choices=COMPANY_SIZE_CHOICES,
        blank = True,
        help_text = 'Number of employees'
    )
    #Industry/sector
    industry = models.CharField(max_length=100, blank=True, help_text= "E.g., IT, Healthcare, Finance")
    
    # ===== REMOTE WORK OPTIONS =====
    
    # Does company offer remote positions?
    offers_remote = models.BooleanField(
        default=False,
        help_text="Does this company offer remote work?"
    )
    
    # Verification status (admin approves companies)
    # Important for real portals to prevent fake companies
    is_verified = models.BooleanField(
        default=False, help_text='admin verification status'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Companies"
        ordering = ['-created_at']
        
    def __str__(self):
        return self.name    