from django.apps import AppConfig


class CandidatesConfig(AppConfig):
    name = 'apps.candidates'

    def ready(self):
        import apps.candidates.signals  # noqa