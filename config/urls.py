from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import routers

from apps.jobs.views import JobOfferViewSet
from apps.candidates.views import CandidateProfileViewSet
from apps.applications.views import ApplicationViewSet
from apps.analysis.views import CVAnalysisViewSet
from apps.users import views as user_views

router = routers.DefaultRouter()
router.register(r'jobs', JobOfferViewSet, basename='jobs')
router.register(r'candidates', CandidateProfileViewSet, basename='candidates')
router.register(r'applications', ApplicationViewSet, basename='applications')
router.register(r'analyses', CVAnalysisViewSet, basename='analyses')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),  # browsable
    path('api/auth/jwt/', include('apps.users.urls_jwt')),  # below: JWT endpoints
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
