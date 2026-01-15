from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import JobSeekerProfile
from .serializers import JobSeekerProfileSerializer

# Create your views here.
class JobSeekerProfileView(APIView):
    permission_classes = [IsAuthenticated]
    #only logged-in users can access
    
    def get(self, request):
        #Get or create profile for loggedin user
        profile, created = JobSeekerProfile.objects.get_or_create(user=request.user)
        serializer = JobSeekerProfileSerializer(profile)
        return Response(serializer.data)
    
    def put(self, request):
        #Get profile of logged-in User
        profile, created = JobSeekerProfile.objects.get_or_create(user=request.user)
        
        serializer = JobSeekerProfileSerializer(
            
            # Update an existing job seeker profile with new data
            # profile = the profile we want to update
            # data=request.data = new information coming from the user (like updated name, email, etc.)
            # partial=True = user doesn't need to send ALL fields, only the ones they want to change
            
            profile,
            data=request.data,
            partial = True  # allows updating only some fields
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status = 400)