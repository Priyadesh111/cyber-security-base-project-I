from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("job_list")
    else:
        form = UserCreationForm()

    return render(request, "accounts/register.html", {"form": form})


def student_login(request):

    # FLAW 4: A07 - Unlimited login attempts allow brute-force attacks.

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        return render(
            request,
            "accounts/login.html",
            {
                "error": "Invalid username or password."
            }
        )

    return render(request, "accounts/login.html")


# FIX: Limit failed login attempts to 5 and lock the session for 5 minutes.

# from datetime import timedelta
# from django.utils import timezone

# MAX_ATTEMPTS = 5
# LOCKOUT_TIME = 5

# failed_attempts = request.session.get("failed_login_attempts", 0)
# lockout_until = request.session.get("lockout_until")

# if lockout_until:
#     lockout_time = timezone.datetime.fromisoformat(lockout_until)
#
#     if timezone.now() < lockout_time:
#         return render(
#             request,
#             "accounts/login.html",
#             {
#                 "error": "Too many failed login attempts. "
#                          "Please try again in 5 minutes."
#             }
#         )
#
#     request.session.pop("lockout_until", None)
#     request.session["failed_login_attempts"] = 0
#     failed_attempts = 0

# On successful login:
# request.session["failed_login_attempts"] = 0
# request.session.pop("lockout_until", None)

# On failed login:
# failed_attempts += 1
# request.session["failed_login_attempts"] = failed_attempts

# if failed_attempts >= MAX_ATTEMPTS:
#     lockout_until = timezone.now() + timedelta(minutes=LOCKOUT_TIME)
#     request.session["lockout_until"] = lockout_until.isoformat()


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")