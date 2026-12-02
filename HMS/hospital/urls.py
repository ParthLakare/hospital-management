from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_doc, name='create_doc'),
    path('read_doc/', views.read_doc, name='read_doc'),
    path('update_doc/<int:did>/', views.update_doc, name='update_doc'),
    path('delete_doc/<int:did>/', views.delete_doc, name='delete_doc'),


    path('create_pat/', views.create_pat, name='create_pat'),
    path('read_pat/', views.read_pat, name='read_pat'),
    path('update_pat/<int:did>/', views.update_pat, name='update_pat'),
    path('delete_pat/<int:did>/', views.delete_pat, name='delete_pat'),




    path('create_app/', views.create_app, name='create_app'),  
    path('read_app/', views.read_app, name='read_app'),
    path('update_app/<int:did>/', views.update_app, name='update_app'),
    path('delete_app/<int:did>/', views.delete_app, name='delete_app'),



]    