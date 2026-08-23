from django.urls import path
from .views import (
    job_list,
    apply_job,
    my_applications,
    job_detail,
    application_detail,
)

urlpatterns = [
    path("", job_list, name="job_list"),
    path("job/<int:job_id>/", job_detail, name="job_detail"),
    path("apply/<int:job_id>/", apply_job, name="apply_job"),
    path("my-applications/", my_applications, name="my_applications"),
    path(
        "application/<int:application_id>/",
        application_detail,
        name="application_detail",
    ),
]