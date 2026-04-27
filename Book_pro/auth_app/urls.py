from django.urls import path
from.views import register_form, login_view, logout_view

urlpatterns =[
    path('register-form/',register_form,name='register_form_url'),
    path('login-view/',login_view, name='login_view_url'),
    path('logout-view/',logout_view,name='logout_view_url')
]