from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Company
from .serializers import CompanySerializer


class CompanyProfileView(APIView):
    """
    Employer manages their own company profile
    
    GET: Fetch my company profile
    POST: Create company profile (first time)
    PUT: Update company profile
    DELETE: Delete company profile
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Fetch company profile of logged-in employer"""
        try:
            # Get company of current logged-in user
            company = Company.objects.get(employer=request.user)
            serializer = CompanySerializer(company)
            return Response(serializer.data)
        
        except Company.DoesNotExist:
            # If no company exists, return helpful message
            return Response(
                {
                    "message": "No company profile found. Please create one.",
                    "has_company": False
                },
                status=status.HTTP_404_NOT_FOUND
            )
    
    def post(self, request):
        """Create new company profile (first time only)"""
        
        # Check if user already has a company
        if Company.objects.filter(employer=request.user).exists():
            return Response(
                {
                    "error": "You already have a company profile.",
                    "hint": "Use PUT method to update your existing company."
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create new company with data from request
        serializer = CompanySerializer(data=request.data)
        
        if serializer.is_valid():
            # Save company and automatically link to logged-in user
            serializer.save(employer=request.user)
            
            return Response(
                {
                    "message": "Company profile created successfully!",
                    "company": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        
        # If validation fails, return errors
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
    def put(self, request):
        """Update existing company profile"""
        
        try:
            # Get existing company of logged-in user
            company = Company.objects.get(employer=request.user)
        except Company.DoesNotExist:
            return Response(
                {
                    "error": "No company profile found.",
                    "hint": "Use POST method to create a company first."
                },
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Update company with new data
        serializer = CompanySerializer(
            company,
            data=request.data,
            partial=True  # Allow updating only some fields (not all required)
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Company profile updated successfully!",
                    "company": serializer.data
                }
            )
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
    def delete(self, request):
        """Delete company profile (careful - this deletes all company data!)"""
        
        try:
            company = Company.objects.get(employer=request.user)
            company_name = company.name  # Save name before deleting
            company.delete()
            
            return Response(
                {
                    "message": f"Company '{company_name}' deleted successfully."
                },
                status=status.HTTP_204_NO_CONTENT
            )
        
        except Company.DoesNotExist:
            return Response(
                {"error": "No company profile found."},
                status=status.HTTP_404_NOT_FOUND
            )


class CompanyListView(APIView):
    """
    PUBLIC VIEW: Anyone can browse verified companies
    Used by: Job seekers exploring companies
    
    GET: List all verified companies
    """
    # No authentication required - public view
    
    def get(self, request):
        """List all verified companies (public access)"""
        
        # Only show verified companies to public
        # This prevents fake/unverified companies from appearing
        companies = Company.objects.filter(is_verified=True)
        
        # Optional: Filter by country or city
        country = request.query_params.get('country', None)
        city = request.query_params.get('city', None)
        industry = request.query_params.get('industry', None)
        
        if country:
            companies = companies.filter(country__icontains=country)
        
        if city:
            companies = companies.filter(city__icontains=city)
        
        if industry:
            companies = companies.filter(industry__icontains=industry)
        
        # Serialize all companies
        serializer = CompanySerializer(companies, many=True)
        
        return Response({
            "count": companies.count(),
            "companies": serializer.data
        })


class CompanyDetailView(APIView):
    """
    PUBLIC VIEW: View single company's full details
    Used by: Job seekers viewing company page before applying
    
    GET: View specific company by ID
    """
    # No authentication required - public view
    
    def get(self, request, company_id):
        """Get detailed info about one company"""
        
        try:
            # Get company by ID (only if verified)
            company = Company.objects.get(
                id=company_id,
                is_verified=True
            )
            
            serializer = CompanySerializer(company)
            return Response(serializer.data)
        
        except Company.DoesNotExist:
            return Response(
                {
                    "error": "Company not found or not verified.",
                    "hint": "Company might be pending verification by admin."
                },
                status=status.HTTP_404_NOT_FOUND
            )
