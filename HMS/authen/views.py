from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    login,
    logout,
    update_session_auth_hash,
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import redirect, render


def signup(request):
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        first_name = request.POST.get('fn', '').strip()
        last_name = request.POST.get('ln', '').strip()
        email = request.POST.get('email', '').strip()
        username = request.POST.get('un', '').strip()
        password = request.POST.get('pw', '')

        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, 'That username is already in use.')
            return redirect('signup')
        elif User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'That email address is already registered.')
            return redirect('signup')
        else:
            try:
                validate_password(password)
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
            else:
                user = User.objects.create_user(
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    password=password,
                )
                messages.success(request, 'Your account was created. Please sign in.')
                return redirect('signin')

    return render(request, 'signup.html')


def signin(request):
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        username = request.POST.get('un', '').strip()
        password = request.POST.get('pw', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'You signed in successfully.')
            return redirect('profile')

        messages.error(request, 'Username or password is incorrect.')

    return render(request, 'signin.html')


@login_required(login_url='signin')
def profile(request):
    return render(request, 'profile.html')


@login_required(login_url='signin')
def signout(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have signed out.')
        return redirect('signin')
    return render(request, 'signout.html')


@login_required(login_url='signin')
def update_det(request):
    user = request.user

    if request.method == 'POST':
        first_name = request.POST.get('fn', '').strip()
        last_name = request.POST.get('ln', '').strip()
        email = request.POST.get('email', '').strip()
        username = request.POST.get('un', '').strip()

        username_taken = User.objects.filter(
            username__iexact=username
        ).exclude(pk=user.pk).exists()
        email_taken = User.objects.filter(
            email__iexact=email
        ).exclude(pk=user.pk).exists()

        if username_taken:
            messages.error(request, 'That username is already in use.')
            return redirect('update_det')
        elif email_taken:
            messages.error(request, 'That email address is already registered.')
            return redirect('update_det')
        else:
            user.first_name = first_name
            user.last_name = last_name
            user.email = email
            user.username = username
            user.save()
            messages.success(request, 'Your details have been updated.')
            return redirect('profile')

    return render(request, 'update_det.html')


@login_required(login_url='signin')
def update_pw(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_p', '')
        new_password = request.POST.get('new_p', '')
        confirm_password = request.POST.get('confirm_p', '')

        if not request.user.check_password(old_password):
            messages.error(request, 'Your current password is incorrect.')
            return redirect('update_pw')
        elif request.user.check_password(new_password):
            messages.error(request, 'Your new password must differ from your current password.')
            return redirect('update_pw')
        elif new_password != confirm_password:
            messages.error(request, 'The new passwords do not match.')
            return redirect('update_pw')
        else:
            try:
                validate_password(new_password, user=request.user)
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
                return redirect('update_pw')
            else:
                request.user.set_password(new_password)
                request.user.save()
                update_session_auth_hash(request, request.user)
                messages.success(request, 'Your password has been updated.')
                return redirect('profile')

    return render(request, 'update_pass.html')
