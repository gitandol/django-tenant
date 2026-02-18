from django.contrib import admin

from decouple import config
from django_tenants.utils import schema_context

from public.models.client import Client, Domain


@admin.register(Domain)
class DominioAdmin(admin.ModelAdmin):
    list_display = ("domain", "tenant", "is_primary")
    list_filter = ("domain",)


@admin.register(Client)
class CampusAdmin(admin.ModelAdmin):
    list_display = ("name", "schema_name")
    search_fields = ("name", "schema_name")

    def save_model(self, request, obj, form, change):
        # FORÇA criação no schema public
        with schema_context("public"):
            super().save_model(request, obj, form, change)

            Domain.objects.get_or_create(
                tenant=obj,
                is_primary=True,
                defaults={
                    "domain": f"{config('PREFIXO_URL', default='teste.')}{obj.schema_name.lower()}{config('SUFIXO_URL', default='.localteste')}"
                }
            )
