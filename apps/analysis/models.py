# apps/analysis/models.py
from django.db import models
from apps.candidates.models import CandidateProfile

class CVAnalysis(models.Model):
    candidate = models.ForeignKey(CandidateProfile, on_delete=models.CASCADE, related_name='analyses')
    ats_score = models.IntegerField(help_text="Overall score 0-100")
    match_percentage = models.IntegerField(default=0)
    score_breakdown = models.JSONField(default=dict, blank=True)
    skills_detected = models.JSONField(default=list, blank=True)
    missing_keywords = models.JSONField(default=list, blank=True)
    suggestions = models.JSONField(default=list, blank=True)
    analyzed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "CV Analyses"
        ordering = ['-analyzed_at']

    def __str__(self):
        return f"Analysis for {self.candidate.user.email} @ {self.analyzed_at.isoformat()}"
