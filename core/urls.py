"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from system.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name= "login.html"), name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
    path('register/', registerview, name="Register_page"),
    path('patients/', display_patient_view, name="Patients_page"),
    path('staff/', display_staff_view, name="Staff_page"),
    path('ward/', display_ward_view, name="Ward_page"),
    path('bed/', display_bed_view, name="Bed_page"),
    path('admission/', display_admission_view, name="Admission_page"),
    path('bill/', display_bill_view, name="Bill_page"),
    path('discharge/', display_discharge_view, name="Bill_page"),
    path('add_patient/', add_patient_view, name="add_patient_page"),
    path('add_staff/', add_staff_view, name="add_staff_page"),
    path('add_ward/', add_ward_view, name="add_ward_page"),
    path('add_bed/', add_bed_view, name="add_bed_page"),
    path('add_admission/', add_admission_view, name="add_admission_page"),
    path('add_bill/', add_bill_view, name="add_bill_page"),
    path('add_discharge/', add_discharge_view, name="add_discharge_page"),
    path('patients/<int:pk>/edit', edit_patient_view, name="edit_patients_page"),
    path('staff/<int:pk>/edit', edit_staff_view, name="edit_staff_page"),
    path('ward/<int:pk>/delete', edit_ward_view, name="edit_ward_page"),
    path('bed/<int:pk>/edit', edit_bed_view, name="edit_bed_page"),
    path('admission/<int:pk>/edit', edit_admission_view, name="edit_admission_page"),
    path('bill/<int:pk>/editt', edit_bill_view, name="edit_bill_page"),
    path('discharge/<int:pk>/edit', edit_discharge_view, name="edit_discharge_page"),
    path('patients/<int:pk>/delete', delete_patient_view, name="delete_patients_page"),
    path('staff/<int:pk>/delete', delete_staff_view, name="delete_staff_page"),
    path('ward/<int:pk>/delete', delete_ward_view, name="delete_ward_page"),
    path('bed/<int:pk>/delete', delete_bed_view, name="delete_bed_page"),
    path('admission/<int:pk>/delete', delete_admission_view, name="delete_admission_page"),
    path('bill/<int:pk>/delete', delete_bill_view, name="delete_bill_page"),
    path('discharge/<int:pk>/delete', delete_discharge_view, name="delete_discharge_page"),

]
