from django.contrib import admin
from .models import *

# Customizing the Admin Site Header/Title
admin.site.site_header = "TEMS_OS // SYSTEM_ADMIN"
admin.site.site_title = "Tems Portfolio Admin"
admin.site.index_title = "Deployment Management"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'updated_at')
    fieldsets = (
        ('Identity', {
            'fields': ('name', 'profile_picture', 'email')
        }),
        ('Professional Data', {
            'fields': ('bio', 'github_url', 'linkedin_url', 'resume')
        }),
    )

    def has_add_permission(self, request):
        # Prevents creating mul tiple profiles; usually, you only need one.
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_featured', 'created_at')
    list_filter = ('is_featured', 'created_at')
    search_fields = ('title', 'description', 'tech_stack')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_featured',)
    
    fieldsets = (
        ('Core Details', {
            'fields': ('title', 'slug', 'description', 'thumbnail')
        }),
        ('Technical Specs', {
            'fields': ('tech_stack', 'github_link', 'live_link', 'is_featured')
        }),
    )

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'start_date', 'is_current')
    list_filter = ('company', 'is_current')
    search_fields = ('role', 'company', 'description')
    ordering = ('-start_date',)