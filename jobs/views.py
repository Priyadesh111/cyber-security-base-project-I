from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Job, Application


def job_list(request):
    jobs = Job.objects.all()

    applied_job_ids = []

    if request.user.is_authenticated:
        applied_job_ids = Application.objects.filter(
            student=request.user
        ).values_list("job_id", flat=True)

    return render(
        request,
        "jobs/job_list.html",
        {
            "jobs": jobs,
            "applied_job_ids": applied_job_ids,
        }
    )


@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    already_applied = Application.objects.filter(
        job=job,
        student=request.user
    ).exists()

    if already_applied:
        return redirect("job_list")

    if request.method == "POST":

        # FLAW 5: A04 - Applications can be submitted after deadline.

        cover_letter = request.POST.get("cover_letter")

        Application.objects.create(
            job=job,
            student=request.user,
            cover_letter=cover_letter
        )

        messages.success(
            request,
            "Application submitted successfully!"
        )

        return redirect("job_list")

    return render(
        request,
        "jobs/apply.html",
        {"job": job}
    )


# FIX: Reject applications submitted after the deadline.

# from django.utils import timezone

# if (
#     job.application_deadline
#     and timezone.now() > job.application_deadline
# ):
#     messages.error(
#         request,
#         "Applications for this job are closed."
#     )
#     return redirect(
#         "job_detail",
#         job_id=job.id
#     )


@login_required
def my_applications(request):
    applications = Application.objects.filter(
        student=request.user
    ).select_related("job")

    return render(
        request,
        "jobs/my_applications.html",
        {"applications": applications}
    )


def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    already_applied = False

    if request.user.is_authenticated:
        already_applied = Application.objects.filter(
            job=job,
            student=request.user
        ).exists()

    return render(
        request,
        "jobs/job_detail.html",
        {
            "job": job,
            "already_applied": already_applied,
        }
    )


# FLAW 1: A01 - Any logged-in user can access another user's application.

@login_required
def application_detail(request, application_id):

    application = get_object_or_404(
        Application,
        id=application_id
    )

    return render(
        request,
        "jobs/application_detail.html",
        {
            "application": application
        }
    )


# FIX: Only allow users to access their own applications.

# application = get_object_or_404(
#     Application,
#     id=application_id,
#     student=request.user
# )