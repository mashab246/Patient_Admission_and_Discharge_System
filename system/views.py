from django.shortcuts import render, redirect
from.models import *
from.forms import *

def registerview(request):
    message = ""

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("login")
    else:
        form = RegisterForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "", context)


def display_patient_view(request):
    patients = Patient.objects.all()

    context = {
        'patients':patients
    }

    return render(request, "dispaly_patient.html", context)

def display_staff_view(request):
    staffs = Staff.objects.all()

    context = {
        'staffs':staffs
    }

    return render(request, "dispaly_staff.html", context)

def display_ward_view(request):
    wards = Ward.objects.all()

    context = {
        'wards': wards
    }

    return render(request, "dispaly_ward.html", context)

def display_bed_view(request):
    beds = Bed.objects.all()

    context = {
        'beds': beds
    }

    return render(request, "dispaly_bed.html", context)

def display_admission_view(request):
    admissions = Admission.objects.all()

    context = {
        'admissions': admissions
    }

    return render(request, "dispaly_admission.html", context)

def display_bill_view(request):
    bills = Bill.objects.all()

    context = {
        'bills': bills
    }

    return render(request, "dispaly_bill.html", context)

def display_discharge_view(request):
    discharges = Discharge.objects.all()

    context = {
        'discharges': discharges
    }

    return render(request, "dispaly_discharge.html", context)


def add_patient_view(request):
    message = ""

    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Patients_page")
    else:
        form = PatientForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_patient.html", context)

def add_staff_view(request):
    message = ""

    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Staff_page")
    else:
        form = StaffForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_staff.html", context)

def add_ward_view(request):
    message = ""

    if request.method == 'POST':
        form = WardForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Ward_page")
    else:
        form = WardForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_ward.html", context)

def add_bed_view(request):
    message = ""

    if request.method == 'POST':
        form = BedForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Bed_page")
    else:
        form = BedForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_bed.html", context)

def add_admission_view(request):
    message = ""

    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Admission_page")
    else:
        form = AdmissionForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_Admission.html", context)

def add_bill_view(request):
    message = ""

    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Bill_page")
    else:
        form = BillForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_bill.html", context)

def add_discharge_view(request):
    message = ""

    if request.method == 'POST':
        form = DischargeForm(request.POST)
        if form.is_vaild():
            form.save()
            message = "Registered successfully"
            return redirect("Discharge_page")
    else:
        form = DischargeForm()

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "add_discharge.html", context)

def edit_patient_view(request, pk):
    message = ""

    edit_patient = Patient.objects.get(pk=pk)

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=edit_patient)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Patients_page")
    else:
        form = PatientForm(instance=edit_patient)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_patient.html", context)

def edit_staff_view(request, pk):
    message = ""

    edit_staff = Staff.objects.get(pk=pk)

    if request.method == 'POST':
        form = StaffForm(request.POST, instance=edit_staff)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Staff_page")
    else:
        form = StaffForm(instance=edit_staff)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_staff.html", context)

def edit_ward_view(request, pk):
    message = ""

    edit_ward = Ward.objects.get(pk=pk)

    if request.method == 'POST':
        form = WardForm(request.POST, instance=edit_ward)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Ward_page")
    else:
        form = WardForm(instance=edit_ward)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_ward.html", context)

def edit_bed_view(request, pk):
    message = ""

    edit_bed = Bed.objects.get(pk=pk)

    if request.method == 'POST':
        form = BedForm(request.POST, instance=edit_bed)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Bed_page")
    else:
        form = BedForm(instance=edit_bed)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_bed.html", context)

def edit_admission_view(request, pk):
    message = ""

    edit_admission = Admission.objects.get(pk=pk)

    if request.method == 'POST':
        form = AdmissionForm(request.POST, instance=edit_admission)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Admission_page")
    else:
        form = AdmissionForm(instance=edit_admission)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_admission.html", context)

def edit_bill_view(request, pk):
    message = ""

    edit_bill = Bill.objects.get(pk=pk)

    if request.method == 'POST':
        form = BillForm(request.POST, instance=edit_bill)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Bill_page")
    else:
        form = BillForm(instance=edit_bill)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_bill.html", context)

def edit_discharge_view(request, pk):
    message = ""

    edit_discharge = Discharge.objects.get(pk=pk)

    if request.method == 'POST':
        form = DischargeForm(request.POST, instance=edit_discharge)
        if form.is_vaild():
            form.save()
            message = "Edited successfully"
            return redirect("Discharge_page")
    else:
        form = DischargeForm(instance=edit_discharge)

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "edit_discharge.html", context)

def delete_patient_view(request, pk):
    message = ""

    delete_patient = Patient.objects.get(pk=pk)

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=delete_patient)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_patient.html", context)

def delete_staff_view(request, pk):
    message = ""

    delete_staff = Staff.objects.get(pk=pk)

    if request.method == 'POST':
        form = StaffForm(request.POST, instance=delete_staff)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_staff.html", context)

def delete_ward_view(request, pk):
    message = ""

    delete_ward = Ward.objects.get(pk=pk)

    if request.method == 'POST':
        form = WardForm(request.POST, instance=delete_ward)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_ward.html", context)

def delete_bed_view(request, pk):
    message = ""

    delete_bed = Bed.objects.get(pk=pk)

    if request.method == 'POST':
        form = BedForm(request.POST, instance=delete_bed)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_bed.html", context)

def delete_admission_view(request, pk):
    message = ""

    delete_admission = Admission.objects.get(pk=pk)

    if request.method == 'POST':
        form = AdmissionForm(request.POST, instance=delete_admission)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_admission.html", context)

def delete_bill_view(request, pk):
    message = ""

    delete_bill = Bill.objects.get(pk=pk)

    if request.method == 'POST':
        form = BillForm(request.POST, instance=delete_bill)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_bill.html", context)

def delete_discharge_view(request, pk):
    message = ""

    delete_discharge = Discharge.objects.get(pk=pk)

    if request.method == 'POST':
        form = DischargeForm(request.POST, instance=delete_discharge)
        if form.is_vaild():
            form.delete()
            message = "deleteed successfully"

    context = {
        'form': form,
        'msg': message
    }

    return render(request, "delete_discharge.html", context)






