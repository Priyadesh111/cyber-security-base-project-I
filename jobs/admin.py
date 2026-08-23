from django.contrib import admin

from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "location",
        "salary",
        "application_deadline",
        "posted_at",
    )

    search_fields = (
        "title",
        "company",
        "location",
    )

    list_filter = (
        "location",
        "posted_at",
        "application_deadline",
    )


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "job",
        "applied_at",
    )

    search_fields = (
        "job__title",
        "job__company",
    )

    list_filter = (
        "applied_at",
    )

    readonly_fields = (
        "student",
        "job",
        "applied_at",
    )