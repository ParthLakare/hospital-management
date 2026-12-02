from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('profile/', views.profile, name='profile'),
    path('signout/', views.signout, name='signout'),
    path('update-details/', views.update_det, name='update_det'),
    path('update-password/', views.update_pw, name='update_pw'),
]
