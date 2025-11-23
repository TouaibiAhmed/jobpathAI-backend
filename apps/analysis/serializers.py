# apps/analysis/serializers.py
from rest_framework import serializers
from .models import CVAnalysis

class CVAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = CVAnalysis
        fields = '__all__'
        read_only_fields = ('analyzed_at',)
