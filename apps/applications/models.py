# apps/applications/models.py
from django.db import models

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "applied", "Applied"
        REVIEWING = "reviewing", "Reviewing"
        INTERVIEW = "interview", "Interview"
        REJECTED = "rejected", "Rejected"
        OFFERED = "offered", "Offered"

    job = models.ForeignKey('jobs.JobOffer', on_delete=models.CASCADE, related_name='applications')
    candidate = models.ForeignKey('candidates.CandidateProfile', on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    applied_at = models.DateTimeField(auto_now_add=True)
    match_score = models.IntegerField(null=True, blank=True)

    class Meta:
        unique_together = ('job', 'candidate')
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.candidate.user.email} -> {self.job.title}"
