from django.db import models

# Create your models here.

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    technology = models.CharField(max_length=100)
    image = models.ImageField(upload_to='project_images/')
    github_url = models.URLField(blank=True)
    live_demo = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('FE', 'Frontend'),
        ('BE', 'Backend'),
        ('DB', 'Database'),
        ('OT', 'Other')
    ]

    name = models.CharField(max_length=50)
    percentage = models.IntegerField(default=80)  # For progress bars
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES)

    def __str__(self):
        return f"{self.name} - {self.percentage}%"

    class Meta:
        ordering = ['name']
