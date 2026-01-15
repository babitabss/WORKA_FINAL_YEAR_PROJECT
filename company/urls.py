from django.urls import path
from .views import (
    CompanyProfileView,
    CompanyListView,
    CompanyDetailView
)

urlpatterns = [
    # Employer manages own company (requires authentication)
    path('Company-profile/', CompanyProfileView.as_view(), name='company-profile'),
    
    # Public: Browse all verified companies (no auth required)
    path('Company-list/', CompanyListView.as_view(), name='company-list'),
    
    # Public: View specific company details (no auth required)
    path('<int:company_id>/', CompanyDetailView.as_view(), name='company-detail'),
]