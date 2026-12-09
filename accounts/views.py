from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordChangeView,
    PasswordChangeDoneView,
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView
)

from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import SignUpForm


class CustomLoginView(LoginView):
    template_name = "accountsTemplates/login.html"


class CustomLogoutView(LogoutView):
    template_name = "accountsTemplates/logout.html"


class SignUpView(CreateView):
    template_name = "accountsTemplates/signup.html"
    form_class = SignUpForm
    success_url = reverse_lazy("login")


class CustomPasswordChangeView(PasswordChangeView):
    template_name = "accountsTemplates/change_password.html"
    success_url = reverse_lazy("change_password_done")


class CustomPasswordChangeDoneView(PasswordChangeDoneView):
    template_name = "accountsTemplates/change_password_done.html"


class CustomPasswordResetView(PasswordResetView):
    template_name = "accountsTemplates/password_reset.html"


class CustomPasswordResetDoneView(PasswordResetDoneView):
    template_name = "accountsTemplates/password_reset_done.html"


class CustomResetConfirmView(PasswordResetConfirmView):
    template_name = "accountsTemplates/password_reset_confirm.html"


class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = "accountsTemplates/password_reset_complete.html"


