# apps/jobs/serializers.py
from rest_framework import serializers
from .models import JobOffer

class JobOfferSerializer(serializers.ModelSerializer):
    recruiter = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = JobOffer
        fields = '__all__'
        read_only_fields = ('created_at','updated_at','recruiter')
