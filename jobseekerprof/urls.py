from django.urls import path
from .views import JobSeekerProfileView

urlpatterns = [
    path('profile/', JobSeekerProfileView.as_view(), name = 'jobseeker-profile'),
]