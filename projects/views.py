from django.shortcuts import render, get_object_or_404
from .models import Project, Skill

# Create your views here.


def portfolio_index(request):
    """Display the portfolio homepage with all projects and skills"""
    projects = Project.objects.all()
    skills = Skill.objects.all()
    
    # Group skills by category
    skills_by_category = {}
    for skill in skills:
        category = skill.get_category_display()
        if category not in skills_by_category:
            skills_by_category[category] = []
        skills_by_category[category].append(skill)
    
    context = {
        'projects': projects,
        'skills': skills,
        'skills_by_category': skills_by_category,
        'name': "Your Name",
        'bio': "Full Stack Developer passionate about Python and Django."
    }
    return render(request, 'portfolio/index.html', context)


def project_detail(request, pk):
    """Display details of a specific project"""
    project = get_object_or_404(Project, pk=pk)
    context = {
        'project': project
    }
    return render(request, 'portfolio/project_detail.html', context)
