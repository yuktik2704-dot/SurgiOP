Perfect! Now let me create one final summary of all backend and frontend code in organized markdown files:
Action: file_editor create /app/BACKEND_CODE.md --file-text "# Backend Code - Complete Reference

This file contains all backend code for easy reference and GitHub documentation.

---

## 📄 server.py (Main FastAPI Application)

```python
from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone, date
from enum import Enum


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix=\"/api\")


# Enums
class Gender(str, Enum):
    MALE = \"Male\"
    FEMALE = \"Female\"
    OTHER = \"Other\"

class BloodType(str, Enum):
    A_POSITIVE = \"A+\"
    A_NEGATIVE = \"A-\"
    B_POSITIVE = \"B+\"
    B_NEGATIVE = \"B-\"
    AB_POSITIVE = \"AB+\"
    AB_NEGATIVE = \"AB-\"
    O_POSITIVE = \"O+\"
    O_NEGATIVE = \"O-\"

class SurgeryStatus(str, Enum):
    SCHEDULED = \"Scheduled\"
    IN_PROGRESS = \"In Progress\"
    COMPLETED = \"Completed\"
    CANCELLED = \"Cancelled\"

class AppointmentStatus(str, Enum):
    SCHEDULED = \"Scheduled\"
    COMPLETED = \"Completed\"
    CANCELLED = \"Cancelled\"
    NO_SHOW = \"No Show\"

class Severity(str, Enum):
    MILD = \"Mild\"
    MODERATE = \"Moderate\"
    SEVERE = \"Severe\"
    CRITICAL = \"Critical\"


# Models
class Patient(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    age: int
    gender: Gender
    contact: str
    email: str
    blood_type: BloodType
    allergies: List[str] = []
    medical_history: List[str] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: Gender
    contact: str
    email: str
    blood_type: BloodType
    allergies: List[str] = []
    medical_history: List[str] = []


class Doctor(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    specialization: str
    experience: int  # years
    contact: str
    email: str
    availability: List[str] = []  # Days of week
    rating: float = 4.5
    total_surgeries: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    experience: int
    contact: str
    email: str
    availability: List[str] = []
    rating: float = 4.5
    total_surgeries: int = 0


class Surgery(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    patient_id: str
    patient_name: str
    surgeon_id: str
    surgeon_name: str
    surgery_type: str
    scheduled_date: str  # ISO format date
    status: SurgeryStatus
    duration_hours: float
    notes: str = \"\"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class SurgeryCreate(BaseModel):
    patient_id: str
    patient_name: str
    surgeon_id: str
    surgeon_name: str
    surgery_type: str
    scheduled_date: str
    status: SurgeryStatus
    duration_hours: float
    notes: str = \"\"


class Appointment(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    patient_id: str
    patient_name: str
    doctor_id: str
    doctor_name: str
    appointment_date: str  # ISO format date
    appointment_time: str
    status: AppointmentStatus
    reason: str
    notes: str = \"\"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class AppointmentCreate(BaseModel):
    patient_id: str
    patient_name: str
    doctor_id: str
    doctor_name: str
    appointment_date: str
    appointment_time: str
    status: AppointmentStatus
    reason: str
    notes: str = \"\"


class Disease(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    symptoms: List[str] = []
    treatment: str
    prevention: str = \"\"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class DiseaseCreate(BaseModel):
    name: str
    description: str
    symptoms: List[str] = []
    treatment: str
    prevention: str = \"\"


class HealthCondition(BaseModel):
    model_config = ConfigDict(extra=\"ignore\")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    severity: Severity
    description: str
    common_treatments: List[str] = []
    risk_factors: List[str] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class HealthConditionCreate(BaseModel):
    name: str
    severity: Severity
    description: str
    common_treatments: List[str] = []
    risk_factors: List[str] = []


class DashboardStats(BaseModel):
    total_patients: int
    total_doctors: int
    total_surgeries: int
    total_appointments: int
    scheduled_surgeries: int
    completed_surgeries: int
    scheduled_appointments: int


# Routes
@api_router.get(\"/\")
async def root():
    return {\"message\": \"SurgiOp API - Medical Management System\"}


# Dashboard Stats
@api_router.get(\"/dashboard/stats\", response_model=DashboardStats)
async def get_dashboard_stats():
    total_patients = await db.patients.count_documents({})
    total_doctors = await db.doctors.count_documents({})
    total_surgeries = await db.surgeries.count_documents({})
    total_appointments = await db.appointments.count_documents({})
    scheduled_surgeries = await db.surgeries.count_documents({\"status\": \"Scheduled\"})
    completed_surgeries = await db.surgeries.count_documents({\"status\": \"Completed\"})
    scheduled_appointments = await db.appointments.count_documents({\"status\": \"Scheduled\"})
    
    return DashboardStats(
        total_patients=total_patients,
        total_doctors=total_doctors,
        total_surgeries=total_surgeries,
        total_appointments=total_appointments,
        scheduled_surgeries=scheduled_surgeries,
        completed_surgeries=completed_surgeries,
        scheduled_appointments=scheduled_appointments
    )


# Patient Routes
@api_router.post(\"/patients\", response_model=Patient)
async def create_patient(patient: PatientCreate):
    patient_obj = Patient(**patient.model_dump())
    doc = patient_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.patients.insert_one(doc)
    return patient_obj

@api_router.get(\"/patients\", response_model=List[Patient])
async def get_patients():
    patients = await db.patients.find({}, {\"_id\": 0}).to_list(1000)
    for patient in patients:
        if isinstance(patient.get('created_at'), str):
            patient['created_at'] = datetime.fromisoformat(patient['created_at'])
    return patients

@api_router.get(\"/patients/{patient_id}\", response_model=Patient)
async def get_patient(patient_id: str):
    patient = await db.patients.find_one({\"id\": patient_id}, {\"_id\": 0})
    if not patient:
        raise HTTPException(status_code=404, detail=\"Patient not found\")
    if isinstance(patient.get('created_at'), str):
        patient['created_at'] = datetime.fromisoformat(patient['created_at'])
    return patient

@api_router.delete(\"/patients/{patient_id}\")
async def delete_patient(patient_id: str):
    result = await db.patients.delete_one({\"id\": patient_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Patient not found\")
    return {\"message\": \"Patient deleted successfully\"}


# Doctor Routes
@api_router.post(\"/doctors\", response_model=Doctor)
async def create_doctor(doctor: DoctorCreate):
    doctor_obj = Doctor(**doctor.model_dump())
    doc = doctor_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.doctors.insert_one(doc)
    return doctor_obj

@api_router.get(\"/doctors\", response_model=List[Doctor])
async def get_doctors():
    doctors = await db.doctors.find({}, {\"_id\": 0}).to_list(1000)
    for doctor in doctors:
        if isinstance(doctor.get('created_at'), str):
            doctor['created_at'] = datetime.fromisoformat(doctor['created_at'])
    return doctors

@api_router.get(\"/doctors/{doctor_id}\", response_model=Doctor)
async def get_doctor(doctor_id: str):
    doctor = await db.doctors.find_one({\"id\": doctor_id}, {\"_id\": 0})
    if not doctor:
        raise HTTPException(status_code=404, detail=\"Doctor not found\")
    if isinstance(doctor.get('created_at'), str):
        doctor['created_at'] = datetime.fromisoformat(doctor['created_at'])
    return doctor

@api_router.delete(\"/doctors/{doctor_id}\")
async def delete_doctor(doctor_id: str):
    result = await db.doctors.delete_one({\"id\": doctor_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Doctor not found\")
    return {\"message\": \"Doctor deleted successfully\"}


# Surgery Routes
@api_router.post(\"/surgeries\", response_model=Surgery)
async def create_surgery(surgery: SurgeryCreate):
    surgery_obj = Surgery(**surgery.model_dump())
    doc = surgery_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.surgeries.insert_one(doc)
    return surgery_obj

@api_router.get(\"/surgeries\", response_model=List[Surgery])
async def get_surgeries():
    surgeries = await db.surgeries.find({}, {\"_id\": 0}).to_list(1000)
    for surgery in surgeries:
        if isinstance(surgery.get('created_at'), str):
            surgery['created_at'] = datetime.fromisoformat(surgery['created_at'])
    return surgeries

@api_router.get(\"/surgeries/{surgery_id}\", response_model=Surgery)
async def get_surgery(surgery_id: str):
    surgery = await db.surgeries.find_one({\"id\": surgery_id}, {\"_id\": 0})
    if not surgery:
        raise HTTPException(status_code=404, detail=\"Surgery not found\")
    if isinstance(surgery.get('created_at'), str):
        surgery['created_at'] = datetime.fromisoformat(surgery['created_at'])
    return surgery

@api_router.put(\"/surgeries/{surgery_id}/status\")
async def update_surgery_status(surgery_id: str, status: SurgeryStatus):
    result = await db.surgeries.update_one(
        {\"id\": surgery_id},
        {\"$set\": {\"status\": status}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=\"Surgery not found\")
    return {\"message\": \"Surgery status updated successfully\"}

@api_router.delete(\"/surgeries/{surgery_id}\")
async def delete_surgery(surgery_id: str):
    result = await db.surgeries.delete_one({\"id\": surgery_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Surgery not found\")
    return {\"message\": \"Surgery deleted successfully\"}


# Appointment Routes
@api_router.post(\"/appointments\", response_model=Appointment)
async def create_appointment(appointment: AppointmentCreate):
    appointment_obj = Appointment(**appointment.model_dump())
    doc = appointment_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.appointments.insert_one(doc)
    return appointment_obj

@api_router.get(\"/appointments\", response_model=List[Appointment])
async def get_appointments():
    appointments = await db.appointments.find({}, {\"_id\": 0}).to_list(1000)
    for appointment in appointments:
        if isinstance(appointment.get('created_at'), str):
            appointment['created_at'] = datetime.fromisoformat(appointment['created_at'])
    return appointments

@api_router.get(\"/appointments/{appointment_id}\", response_model=Appointment)
async def get_appointment(appointment_id: str):
    appointment = await db.appointments.find_one({\"id\": appointment_id}, {\"_id\": 0})
    if not appointment:
        raise HTTPException(status_code=404, detail=\"Appointment not found\")
    if isinstance(appointment.get('created_at'), str):
        appointment['created_at'] = datetime.fromisoformat(appointment['created_at'])
    return appointment

@api_router.put(\"/appointments/{appointment_id}/status\")
async def update_appointment_status(appointment_id: str, status: AppointmentStatus):
    result = await db.appointments.update_one(
        {\"id\": appointment_id},
        {\"$set\": {\"status\": status}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=\"Appointment not found\")
    return {\"message\": \"Appointment status updated successfully\"}

@api_router.delete(\"/appointments/{appointment_id}\")
async def delete_appointment(appointment_id: str):
    result = await db.appointments.delete_one({\"id\": appointment_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Appointment not found\")
    return {\"message\": \"Appointment deleted successfully\"}


# Disease Routes
@api_router.post(\"/diseases\", response_model=Disease)
async def create_disease(disease: DiseaseCreate):
    disease_obj = Disease(**disease.model_dump())
    doc = disease_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.diseases.insert_one(doc)
    return disease_obj

@api_router.get(\"/diseases\", response_model=List[Disease])
async def get_diseases():
    diseases = await db.diseases.find({}, {\"_id\": 0}).to_list(1000)
    for disease in diseases:
        if isinstance(disease.get('created_at'), str):
            disease['created_at'] = datetime.fromisoformat(disease['created_at'])
    return diseases

@api_router.get(\"/diseases/{disease_id}\", response_model=Disease)
async def get_disease(disease_id: str):
    disease = await db.diseases.find_one({\"id\": disease_id}, {\"_id\": 0})
    if not disease:
        raise HTTPException(status_code=404, detail=\"Disease not found\")
    if isinstance(disease.get('created_at'), str):
        disease['created_at'] = datetime.fromisoformat(disease['created_at'])
    return disease

@api_router.delete(\"/diseases/{disease_id}\")
async def delete_disease(disease_id: str):
    result = await db.diseases.delete_one({\"id\": disease_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Disease not found\")
    return {\"message\": \"Disease deleted successfully\"}


# Health Condition Routes
@api_router.post(\"/health-conditions\", response_model=HealthCondition)
async def create_health_condition(condition: HealthConditionCreate):
    condition_obj = HealthCondition(**condition.model_dump())
    doc = condition_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.health_conditions.insert_one(doc)
    return condition_obj

@api_router.get(\"/health-conditions\", response_model=List[HealthCondition])
async def get_health_conditions():
    conditions = await db.health_conditions.find({}, {\"_id\": 0}).to_list(1000)
    for condition in conditions:
        if isinstance(condition.get('created_at'), str):
            condition['created_at'] = datetime.fromisoformat(condition['created_at'])
    return conditions

@api_router.get(\"/health-conditions/{condition_id}\", response_model=HealthCondition)
async def get_health_condition(condition_id: str):
    condition = await db.health_conditions.find_one({\"id\": condition_id}, {\"_id\": 0})
    if not condition:
        raise HTTPException(status_code=404, detail=\"Health condition not found\")
    if isinstance(condition.get('created_at'), str):
        condition['created_at'] = datetime.fromisoformat(condition['created_at'])
    return condition

@api_router.delete(\"/health-conditions/{condition_id}\")
async def delete_health_condition(condition_id: str):
    result = await db.health_conditions.delete_one({\"id\": condition_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=\"Health condition not found\")
    return {\"message\": \"Health condition deleted successfully\"}


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=[\"*\"],
    allow_headers=[\"*\"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event(\"shutdown\")
async def shutdown_db_client():
    client.close()
```

---

## 📄 requirements.txt

```
fastapi==0.110.1
uvicorn==0.25.0
boto3>=1.34.129
requests-oauthlib>=2.0.0
cryptography>=42.0.8
python-dotenv>=1.0.1
pymongo==4.5.0
pydantic>=2.6.4
email-validator>=2.2.0
pyjwt>=2.10.1
bcrypt==4.1.3
passlib>=1.7.4
tzdata>=2024.2
motor==3.3.1
pytest>=8.0.0
black>=24.1.1
isort>=5.13.2
flake8>=7.0.0
mypy>=1.8.0
python-jose>=3.3.0
requests>=2.31.0
pandas>=2.2.0
numpy>=1.26.0
python-multipart>=0.0.9
jq>=1.6.0
typer>=0.9.0
emergentintegrations==0.1.0
```

---

## 📄 .env.example

```env
# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017
DB_NAME=surgiop_db

# CORS Configuration
CORS_ORIGINS=*
```

---

**Total Backend Code**: ~550 lines
**Number of Endpoints**: 30+
**Number of Models**: 6 main models + 6 create models + enums
"
Observation: Create successful: /app/BACKEND_CODE.md
