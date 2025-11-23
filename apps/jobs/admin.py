from django.contrib import admin
from .models import JobOffer

@admin.register(JobOffer)
class JobOfferAdmin(admin.ModelAdmin):
    list_display = ('title','company','recruiter','job_type','is_active','created_at')
    list_filter = ('job_type','is_active')
    search_fields = ('title','company','description')
