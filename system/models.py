from django.db import models

class Patient(models.Model):
    GENDER_OPTIONS = [
        ("M","Male"),
        ("F","Female")
    ]

    patient_number = models.AutoField()
    fullname =models.CharField(max_length=50)
    gender = models.CharField(max_length=20, choices=GENDER_OPTIONS)
    date_of_birth = models.DateField(verbose_name="Date of Birth")
    national_id_no = models.CharField(max_length=100, blank=True)
    phone_no = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    next_of_kin = models.CharField(max_length=50)
    next_of_kin_phoneNo = models.CharField(max_length=50)
    insurance_provider = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.patient_number} - {self.fullname}"

class Staff(models.Model):
    Staff_roles = [
        ("Doc","Doctor"),
        ("Nurse","Nurse"),
        ("Records Officer","Records Officer"),
        ("Billing Officer","Billing Officer")
    ]

    staff_id = models.CharField(max_length=100)
    fullname = models.CharField(max_length=100)
    role = models.CharField(max_length=100, choices=Staff_roles)
    specialisation = models.CharField(max_length=50)
    assigned_ward = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.fullname} - {self.role}"

class Ward(models.Model):
    WARD_TYPES = [
        ("Male","Male"),
        ("Female","Female"),
        ("Paediatric","Paediatric"),
        ("Maternity","Maternity"),
        ("Private","Private")
    ]

    ward_code = models.CharField(max_length=100)
    ward_name = models.CharField(max_length=100)
    ward_type = models.CharField(max_length=100, choices=WARD_TYPES)
    daily_bed_charge = models.PositiveIntegerField(verbose_name="Bed Charge per Day")

    def __str__(self):
        return f"{self.ward_name} - {self.ward_type}"

class Bed(models.Model):
    STATUS = [
        ("Available","Available"),
        ("Occupied","Occupied"),
        ("Under Cleaning","Under Cleaning")
    ]

    bed_number = models.PositiveIntegerField()
    ward = models.ForeignKey(
        Ward,
        on_delete=models.SET_NULL,
        null= True
    )
    status = models.CharField(max_length=100, choices=STATUS)

    def __str__(self):
        return f"{self.bed_number} - {self.ward} - {self.status}"

class Admission(models.Model):
    ADMISSION_TYPE = [
        ("Emergency","Emergency"),
        ("Elective","Elective"),
        ("Referral","Referral")
    ]

    STATUS_TYPE = [
        ("Admitted","Admitted"),
        ("Discharged","Discharged")
    ]

    admission_no = models.AutoField(max_digits=20)
    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT
    )
    admitting_doctor = models.CharField(max_length=50)
    ward = models.ForeignKey(
        Ward,
        on_delete=models.SET_NULL,
        null=True
    )
    bed = models.ForeignKey(
        Bed,
        on_delete=models.SET_NULL,
        null=True
    )
    Admission_date_and_time = models.DateTimeField(auto_now=True)
    admission_type = models.CharField(max_length=100, choices=ADMISSION_TYPE)
    reason_for_admission = models.CharField(max_length=100)
    status = models.CharField(max_length=50, choices=STATUS_TYPE)

    def __str__(self):
        return f"{self.admission_no} - {self.admission_type}"

class Bill(models.Model):
    Pay_method = [
        ("cash","Cash"),
        ("MM","Mobile Money"),
        ("Insurance","Insurance"),
        ("Bank","Bank")
    ]
    admission = models.ForeignKey(
        Admission,
        on_delete=models.PROTECT
    )
    bed_charges = models.PositiveIntegerField()
    medication_charges = models.PositiveIntegerField()
    labaratory_charges = models.PositiveIntegerField()
    procedure_charges = models.PositiveIntegerField()
    insurance_cover_amount =models.PositiveIntegerField()
    total_amount = models.PositiveIntegerField()
    amount_paid = models.PositiveIntegerField()
    payment_method = models.CharField(max_length=100, choices=Pay_method)
    last_payment_date = models.DateField()
    balance = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.amount_paid} - {self.balance}"

class Discharge(models.Model):
    DISCHARGE_TYPE = [
        ("Recovered","Recovered"),
        ("Referred","Referred"),
        ("Against_Medical_Advice","Against_Medical_Advice"),
        ("Deceased","Deceased")
    ]

    discharge_date_and_time = models.DateTimeField()
    final_diagnosis = models.CharField(max_length=100)
    discharge_type = models.CharField(max_length=100, choices=DISCHARGE_TYPE)
    discharge_summary = models.TextField(max_length=500)
    follow_up_date = models.DateField()

    def __str__(self):
        return f"{self.discharge_date_and_time} - {self.discharge_type} - {self.discharge_summary} - {self.follow_up_date}"

