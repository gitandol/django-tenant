from django.http import JsonResponse
from django.views import View


class Home(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse(
            {
                "status": "ok",
                "service": "django-tenant",
                "tenant": getattr(request, "tenant", None).schema_name
                if hasattr(request, "tenant")
                else "public",
            }
        )
