from fastapi import FastAPI, HTTPException
from peewee import DoesNotExist

from models import (
    Doctor,
    Patient,
    Disease,
    Department,
    DrPatient,
    PatientDisease,
    DoctorDepartment
)

app = FastAPI()


@app.get('/doctor/show')
def doctor_show():

    doctors = Doctor.select().order_by(Doctor.id.desc())

    lst = []

    for doctor in doctors:

        lst.append({
            'id': doctor.id,
            'dname': doctor.dname,
            'dfamily': doctor.dfamily,
            'dfellowship': doctor.dfellowship
        })

    return {'doctors': lst}


@app.post('/doctor/add')
def doctor_add(dname: str, dfamily: str, dfellowship: str):

    doctor = Doctor.create(
        dname=dname,
        dfamily=dfamily,
        dfellowship=dfellowship
    )

    return {
        'id': doctor.id,
        'dname': doctor.dname,
        'dfamily': doctor.dfamily,
        'dfellowship': doctor.dfellowship
    }


@app.put('/doctor/update/{id}')
def doctor_update(
    id: int,
    new_dname: str,
    new_dfamily: str,
    new_dfellowship: str
):

    try:

        doctor = Doctor.get_by_id(id)

        doctor.dname = new_dname
        doctor.dfamily = new_dfamily
        doctor.dfellowship = new_dfellowship

        doctor.save()

        return {
            'id': doctor.id,
            'dname': doctor.dname,
            'dfamily': doctor.dfamily,
            'dfellowship': doctor.dfellowship
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='doctor not found'
        )


@app.delete('/doctor/delete')
def doctor_delete(id: int):

    try:

        doctor = Doctor.get_by_id(id)

        doctor.delete_instance()

        return {'message': 'doctor deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='doctor not found'
        )
        


@app.get('/patient/show')
def patient_show():

    patients = Patient.select().order_by(Patient.id.desc())

    lst = []

    for patient in patients:

        lst.append({
            'id': patient.id,
            'pname': patient.pname,
            'pfamily': patient.pfamily,
            'phone': patient.phone,
            'age': patient.age
        })

    return {'patients': lst}


@app.post('/patient/add')
def patient_add(
    pname: str,
    pfamily: str,
    phone: str,
    age: int
):

    patient = Patient.create(
        pname=pname,
        pfamily=pfamily,
        phone=phone,
        age=age
    )

    return {
        'id': patient.id,
        'pname': patient.pname,
        'pfamily': patient.pfamily,
        'phone': patient.phone,
        'age': patient.age
    }


@app.put('/patient/update/{id}')
def patient_update(
    id: int,
    new_pname: str,
    new_pfamily: str,
    new_phone: str,
    new_age: int
):

    try:

        patient = Patient.get_by_id(id)

        patient.pname = new_pname
        patient.pfamily = new_pfamily
        patient.phone = new_phone
        patient.age = new_age

        patient.save()

        return {
            'id': patient.id,
            'pname': patient.pname,
            'pfamily': patient.pfamily,
            'phone': patient.phone,
            'age': patient.age
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='patient not found'
        )


@app.delete('/patient/delete')
def patient_delete(id: int):

    try:

        patient = Patient.get_by_id(id)

        patient.delete_instance()

        return {'message': 'patient deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='patient not found'
        )
        

@app.get('/disease/show')
def disease_show():

    diseases = Disease.select().order_by(Disease.id.desc())

    lst = []

    for disease in diseases:

        lst.append({
            'id': disease.id,
            'diname': disease.diname
        })

    return {'diseases': lst}


@app.post('/disease/add')
def disease_add(diname: str):

    disease = Disease.create(diname=diname)

    return {
        'id': disease.id,
        'diname': disease.diname
    }


@app.put('/disease/update/{id}')
def disease_update(id: int, new_diname: str):

    try:

        disease = Disease.get_by_id(id)

        disease.diname = new_diname

        disease.save()

        return {
            'id': disease.id,
            'diname': disease.diname
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='disease not found'
        )


@app.delete('/disease/delete')
def disease_delete(id: int):

    try:

        disease = Disease.get_by_id(id)

        disease.delete_instance()

        return {'message': 'disease deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='disease not found'
        )
        


@app.get('/department/show')
def department_show():

    departments = Department.select().order_by(Department.id.desc())

    lst = []

    for department in departments:

        lst.append({
            'id': department.id,
            'dpname': department.dpname
        })

    return {'departments': lst}


@app.post('/department/add')
def department_add(dpname: str):

    department = Department.create(dpname=dpname)

    return {
        'id': department.id,
        'dpname': department.dpname
    }


@app.put('/department/update/{id}')
def department_update(id: int, new_dpname: str):

    try:

        department = Department.get_by_id(id)

        department.dpname = new_dpname

        department.save()

        return {
            'id': department.id,
            'dpname': department.dpname
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='department not found'
        )


@app.delete('/department/delete')
def department_delete(id: int):

    try:

        department = Department.get_by_id(id)

        department.delete_instance()

        return {'message': 'department deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='department not found'
        )
        

@app.get('/drpatient/show')
def drpatient_show():

    drpatients = DrPatient.select().order_by(DrPatient.id.desc())

    lst = []

    for drpatient in drpatients:

        lst.append({
            'id': drpatient.id,
            'doctor_id': drpatient.doctor.id,
            'patient_id': drpatient.patient.id
        })

    return {'drpatients': lst}


@app.post('/drpatient/add')
def drpatient_add(doctor_id: int, patient_id: int):

    try:

        doctor = Doctor.get_by_id(doctor_id)
        patient = Patient.get_by_id(patient_id)

        drpatient = DrPatient.create(
            doctor=doctor,
            patient=patient
        )

        return {
            'id': drpatient.id,
            'doctor_id': drpatient.doctor.id,
            'patient_id': drpatient.patient.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='doctor or patient not found'
        )


@app.put('/drpatient/update/{id}')
def drpatient_update(
    id: int,
    doctor_id: int,
    patient_id: int
):

    try:

        drpatient = DrPatient.get_by_id(id)

        drpatient.doctor = Doctor.get_by_id(doctor_id)
        drpatient.patient = Patient.get_by_id(patient_id)

        drpatient.save()

        return {
            'id': drpatient.id,
            'doctor_id': drpatient.doctor.id,
            'patient_id': drpatient.patient.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )


@app.delete('/drpatient/delete')
def drpatient_delete(id: int):

    try:

        drpatient = DrPatient.get_by_id(id)

        drpatient.delete_instance()

        return {'message': 'drpatient deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )
        


@app.get('/patientdisease/show')
def patientdisease_show():

    patientdiseases = PatientDisease.select().order_by(PatientDisease.id.desc())

    lst = []

    for patientdisease in patientdiseases:

        lst.append({
            'id': patientdisease.id,
            'patient_id': patientdisease.patient.id,
            'disease_id': patientdisease.disease.id
        })

    return {'patientdiseases': lst}


@app.post('/patientdisease/add')
def patientdisease_add(patient_id: int, disease_id: int):

    try:

        patient = Patient.get_by_id(patient_id)
        disease = Disease.get_by_id(disease_id)

        patientdisease = PatientDisease.create(
            patient=patient,
            disease=disease
        )

        return {
            'id': patientdisease.id,
            'patient_id': patientdisease.patient.id,
            'disease_id': patientdisease.disease.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='patient or disease not found'
        )


@app.put('/patientdisease/update/{id}')
def patientdisease_update(
    id: int,
    patient_id: int,
    disease_id: int
):

    try:

        patientdisease = PatientDisease.get_by_id(id)

        patientdisease.patient = Patient.get_by_id(patient_id)
        patientdisease.disease = Disease.get_by_id(disease_id)

        patientdisease.save()

        return {
            'id': patientdisease.id,
            'patient_id': patientdisease.patient.id,
            'disease_id': patientdisease.disease.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )


@app.delete('/patientdisease/delete')
def patientdisease_delete(id: int):

    try:

        patientdisease = PatientDisease.get_by_id(id)

        patientdisease.delete_instance()

        return {'message': 'patientdisease deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )
        


@app.get('/doctordepartment/show')
def doctordepartment_show():

    doctordepartments = DoctorDepartment.select().order_by(DoctorDepartment.id.desc())

    lst = []

    for doctordepartment in doctordepartments:

        lst.append({
            'id': doctordepartment.id,
            'doctor_id': doctordepartment.doctor.id,
            'department_id': doctordepartment.department.id
        })

    return {'doctordepartments': lst}


@app.post('/doctordepartment/add')
def doctordepartment_add(doctor_id: int, department_id: int):

    try:

        doctor = Doctor.get_by_id(doctor_id)
        department = Department.get_by_id(department_id)

        doctordepartment = DoctorDepartment.create(
            doctor=doctor,
            department=department
        )

        return {
            'id': doctordepartment.id,
            'doctor_id': doctordepartment.doctor.id,
            'department_id': doctordepartment.department.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='doctor or department not found'
        )


@app.put('/doctordepartment/update/{id}')
def doctordepartment_update(
    id: int,
    doctor_id: int,
    department_id: int
):

    try:

        doctordepartment = DoctorDepartment.get_by_id(id)

        doctordepartment.doctor = Doctor.get_by_id(doctor_id)
        doctordepartment.department = Department.get_by_id(department_id)

        doctordepartment.save()

        return {
            'id': doctordepartment.id,
            'doctor_id': doctordepartment.doctor.id,
            'department_id': doctordepartment.department.id
        }

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )


@app.delete('/doctordepartment/delete')
def doctordepartment_delete(id: int):

    try:

        doctordepartment = DoctorDepartment.get_by_id(id)

        doctordepartment.delete_instance()

        return {'message': 'doctordepartment deleted'}

    except DoesNotExist:

        raise HTTPException(
            status_code=404,
            detail='record not found'
        )