from django.apps import AppConfig


class TenancyConfig(AppConfig):
    name = "shared.infra.tenancy"
    label = "tenancy"
    verbose_name = "Multi-tenant"
