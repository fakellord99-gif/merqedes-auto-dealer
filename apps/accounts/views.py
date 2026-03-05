"""
Accounts views - login, logout, registration (presentation layer).
"""
from django.shortcuts import render, redirect
from django.views.generic import FormView, CreateView
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView as AuthLoginView
from django.urls import reverse_lazy
from django.contrib import messages

from apps.accounts.forms import LoginForm, RegisterForm
from apps.core.services import ActivityLogService


class LoginView(AuthLoginView):
    """Login page - Django session auth."""
    form_class = LoginForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        login(self.request, form.get_user())
        ActivityLogService.log(
            form.get_user(), 'login',
            message='Web login',
            request=self.request,
        )
        messages.success(self.request, 'You are logged in.')
        return redirect(self.get_success_url())

    def get_success_url(self):
        return self.request.GET.get('next') or reverse_lazy('home')


def logout_view(request):
    """Logout and redirect."""
    if request.user.is_authenticated:
        ActivityLogService.log(request.user, 'logout', message='Web logout', request=request)
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


class RegisterView(CreateView):
    """Registration page."""
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        ActivityLogService.log(user, 'register', message=f'Registered {user.email}', request=self.request)
        messages.success(self.request, 'Account created. You are logged in.')
        return redirect(self.success_url)
