from peewee import (
    SqliteDatabase,
    Model,
    CharField,
    IntegerField,
    ForeignKeyField
)

db = SqliteDatabase('hospital.db')


class BaseModel(Model):
    class Meta:
        database = db


class Doctor(BaseModel):
    dname = CharField(max_length=20)
    dfamily = CharField(max_length=20)
    dfellowship = CharField(max_length=30)


class Patient(BaseModel):
    pname = CharField(max_length=20)
    pfamily = CharField(max_length=20)
    phone = CharField(max_length=15)
    age = IntegerField()


class Disease(BaseModel):
    diname = CharField(max_length=30)


class Department(BaseModel):
    dpname = CharField(max_length=30)


class DrPatient(BaseModel):
    doctor = ForeignKeyField(Doctor)
    patient = ForeignKeyField(Patient)


class PatientDisease(BaseModel):
    patient = ForeignKeyField(Patient)
    disease = ForeignKeyField(Disease)


class DoctorDepartment(BaseModel):
    doctor = ForeignKeyField(Doctor)
    department = ForeignKeyField(Department)


db.create_tables([
    Doctor,
    Patient,
    Disease,
    Department,
    DrPatient,
    PatientDisease,
    DoctorDepartment
])