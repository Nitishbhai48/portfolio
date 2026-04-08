from django.contrib import admin
from .models import Project, Skill

# Register your models here.

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'technology', 'created_at')
    list_filter = ('created_at', 'technology')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Project Info', {
            'fields': ('title', 'description', 'technology')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Links', {
            'fields': ('github_url', 'live_demo')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'percentage')
    list_filter = ('category',)
    search_fields = ('name',)
    fieldsets = (
        ('Skill Info', {
            'fields': ('name', 'category', 'percentage')
        }),
    )
