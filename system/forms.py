from django import forms 
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = "__all__"

class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = "__all__"

class WardForm(forms.ModelForm):
    class Meta:
        model = Ward
        fields = "__all__"

class BedForm(forms.ModelForm):
    class Meta:
        model = Bed
        fields = "__all__"

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = Admission
        fields = "__all__"

class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = "__all__"

class DischargeForm(forms.ModelForm):
    class Meta:
        model = Discharge
        fields = "__all__"

class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["Username", "Email", "Password1", "Password2"]