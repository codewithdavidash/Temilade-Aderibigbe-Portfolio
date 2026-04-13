from django.shortcuts import render, get_object_or_404
from .models import Profile, Skill, Project, Experience

def index(request):
    """The main portfolio homepage view."""
    # Renamed from UserProfile to Profile to match updated models.py
    profile = Profile.objects.first()
    
    # Technical Stack - categorized or ordered
    skills = Skill.objects.all().order_by('category', '-proficiency')
    
    # Project Sorting
    # featured_projects are prioritized for the main grid
    featured_projects = Project.objects.filter(is_featured=True)
    other_projects = Project.objects.filter(is_featured=False)
    
    # Work history - handled by Meta ordering in models.py
    experience = Experience.objects.all()

    context = {
        'profile': profile,
        'skills': skills,
        'featured_projects': featured_projects,
        'other_projects': other_projects,
        'experience': experience,
    }
    
    return render(request, 'core/index.html', context)

def project_detail(request, slug):
    """A separate page for detailed project technical documentation."""
    project = get_object_or_404(Project, slug=slug)
    # Including profile here too in case your detail page needs navbar contact info
    profile = Profile.objects.first() 
    
    return render(request, 'core/project_detail.html', {
        'project': project,
        'profile': profile
    })