from django.db import models
from users.models import CustomUser  # importing user model

# Create your models here.
class JobSeekerProfile(models.Model):
      # One profile belongs to exactly one user
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    skills = models.TextField(blank= True)
    education = models.TextField(blank = True)
    experience = models.TextField(blank = True)
    resume = models.FileField(upload_to='resume/', blank= False, null= False)
    
    # ===== NEW LOCATION FIELDS (Add these) =====
    
    # Current location (where you live now)
    current_country = models.CharField(
        max_length=100,
        blank=True,
        help_text="Your current country (e.g., Nepal, USA, India)"
    )
    
    current_city = models.CharField(
        max_length=100,
        blank=True,
        help_text="Your current city (e.g., Kathmandu, New York)"
    )
    
    # Preferred job locations (where you want to work)
    preferred_countries = models.TextField(
        blank=True,
        help_text="Countries where you want to work (comma-separated: Nepal, USA, UK)"
    )
    
    preferred_cities = models.TextField(
        blank=True,
        help_text="Cities where you want to work (comma-separated: Kathmandu, New York)"
    )
    
    # ===== NEW CONTACT FIELDS (Add these) =====
    # Important: Employers need to contact you!
    
    phone = models.CharField(
        max_length=20,
        blank=True,
        help_text="Your contact phone number"
    )
    
    linkedin_url = models.URLField(
        blank=True,
        help_text="Your LinkedIn profile URL"
    )
    
    portfolio_url = models.URLField(
        blank=True,
        help_text="Your portfolio or GitHub URL"
    )
    
    # ===== NEW WORK PREFERENCES (Add these) =====
    
    # Open to remote work?
    open_to_remote = models.BooleanField(
        default=True,
        help_text="Are you open to remote job opportunities?"
    )
    
    # Willing to relocate?
    willing_to_relocate = models.BooleanField(
        default=False,
        help_text="Are you willing to relocate to another city/country?"
    )
    
   
    def __str__(self):
        return self.user.username  # shows username in admin