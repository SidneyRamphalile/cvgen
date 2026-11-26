from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile
from xhtml2pdf import pisa

def dashboard(request):
    resumes = Profile.objects.all()  # This line retrieves all Profile objects but doesn't do anything with them
    return render(request, 'myapp/dashboard.html', {'resumes': resumes})

# Create your views here.
def save_profile(request):
    if request.method == 'POST':
        # Step 1: Create a new Profile object with the data from the form
        profile = Profile.objects.create(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            degree=request.POST.get('degree', ''),
            school=request.POST.get('school', ''),
            university=request.POST.get('university', ''),
            summary=request.POST.get('summary', ''),
            previous_work=request.POST.get('previous_work', ''),
            skills=request.POST.get('skills', ''),
            # Step 2: Save the Profile object to the database
        )
        return redirect('dashboard')  # Redirect to the dashboard after saving the profile
    return render(request, 'myapp/accept.html')


def resume(request, id):
    user_profile = get_object_or_404(Profile, id=id)
    return render(request, 'myapp/resume.html', {'user_profile': user_profile})

def download_resume(request, id):
    user_profile = get_object_or_404(Profile, id=id)
