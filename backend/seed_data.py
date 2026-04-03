Now let me create a seed data script to populate the database with fake data:
Action: file_editor create /app/backend/seed_data.py --file-text "\"\"\"
Seed script to populate the SurgiOp database with fake data
\"\"\"
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from pathlib import Path
import uuid
from datetime import datetime, timezone, timedelta
import random

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]


# Fake data
PATIENT_NAMES = [
    \"John Smith\", \"Emma Johnson\", \"Michael Williams\", \"Sarah Brown\",
    \"David Jones\", \"Emily Davis\", \"Robert Miller\", \"Jessica Wilson\",
    \"William Moore\", \"Ashley Taylor\", \"James Anderson\", \"Amanda Thomas\",
    \"Christopher Jackson\", \"Stephanie White\", \"Daniel Harris\", \"Jennifer Martin\",
    \"Matthew Thompson\", \"Michelle Garcia\", \"Joseph Martinez\", \"Lisa Robinson\",
    \"Andrew Clark\", \"Karen Rodriguez\", \"Ryan Lewis\", \"Nancy Lee\",
    \"Nicholas Walker\", \"Betty Hall\", \"Kevin Allen\", \"Sandra Young\",
    \"Brian Hernandez\", \"Donna King\", \"George Wright\", \"Carol Lopez\",
    \"Edward Hill\", \"Sharon Scott\", \"Jason Green\", \"Kimberly Adams\",
    \"Justin Baker\", \"Susan Nelson\", \"Tyler Carter\", \"Dorothy Mitchell\"
]

DOCTOR_NAMES = [
    \"Dr. Sarah Mitchell\", \"Dr. Robert Chen\", \"Dr. Maria Rodriguez\",
    \"Dr. James Patterson\", \"Dr. Lisa Anderson\", \"Dr. David Kumar\",
    \"Dr. Jennifer Lee\", \"Dr. Michael Thompson\", \"Dr. Emily Wilson\",
    \"Dr. Christopher Brown\", \"Dr. Rachel Green\", \"Dr. Steven Park\",
    \"Dr. Amanda Foster\", \"Dr. John Martinez\", \"Dr. Rebecca Taylor\"
]

SPECIALIZATIONS = [
    \"Cardiothoracic Surgery\", \"Neurosurgery\", \"Orthopedic Surgery\",
    \"General Surgery\", \"Plastic Surgery\", \"Vascular Surgery\",
    \"Pediatric Surgery\", \"Trauma Surgery\", \"Oncology Surgery\",
    \"Bariatric Surgery\", \"Cardiology\", \"Internal Medicine\",
    \"Emergency Medicine\", \"Anesthesiology\", \"Radiology\"
]

SURGERY_TYPES = [
    \"Appendectomy\", \"Cholecystectomy\", \"Hernia Repair\", \"Coronary Bypass\",
    \"Hip Replacement\", \"Knee Replacement\", \"Spinal Fusion\", \"Cataract Surgery\",
    \"Cesarean Section\", \"Mastectomy\", \"Prostatectomy\", \"Thyroidectomy\",
    \"Tonsillectomy\", \"Gastric Bypass\", \"Arthroscopy\", \"Angioplasty\",
    \"Brain Tumor Removal\", \"Cardiac Valve Replacement\", \"Liver Resection\",
    \"Lung Lobectomy\"
]

DISEASES = [
    {
        \"name\": \"Hypertension\",
        \"description\": \"High blood pressure that can lead to serious health complications\",
        \"symptoms\": [\"Headaches\", \"Shortness of breath\", \"Nosebleeds\", \"Chest pain\"],
        \"treatment\": \"Lifestyle changes, ACE inhibitors, beta-blockers, diuretics\",
        \"prevention\": \"Regular exercise, healthy diet, stress management, limited alcohol\"
    },
    {
        \"name\": \"Type 2 Diabetes\",
        \"description\": \"Chronic condition affecting blood sugar regulation\",
        \"symptoms\": [\"Increased thirst\", \"Frequent urination\", \"Fatigue\", \"Blurred vision\", \"Slow healing wounds\"],
        \"treatment\": \"Metformin, insulin therapy, lifestyle modifications, regular monitoring\",
        \"prevention\": \"Weight management, regular physical activity, balanced diet\"
    },
    {
        \"name\": \"Coronary Artery Disease\",
        \"description\": \"Narrowing of coronary arteries due to plaque buildup\",
        \"symptoms\": [\"Chest pain\", \"Shortness of breath\", \"Heart palpitations\", \"Fatigue\"],
        \"treatment\": \"Statins, antiplatelet drugs, angioplasty, bypass surgery\",
        \"prevention\": \"Healthy diet, exercise, no smoking, stress management\"
    },
    {
        \"name\": \"Asthma\",
        \"description\": \"Chronic respiratory condition causing airway inflammation\",
        \"symptoms\": [\"Wheezing\", \"Coughing\", \"Chest tightness\", \"Shortness of breath\"],
        \"treatment\": \"Inhaled corticosteroids, bronchodilators, leukotriene modifiers\",
        \"prevention\": \"Avoid triggers, use air purifiers, get vaccinated\"
    },
    {
        \"name\": \"Osteoarthritis\",
        \"description\": \"Degenerative joint disease affecting cartilage\",
        \"symptoms\": [\"Joint pain\", \"Stiffness\", \"Swelling\", \"Reduced range of motion\"],
        \"treatment\": \"Pain relievers, physical therapy, joint replacement surgery\",
        \"prevention\": \"Maintain healthy weight, regular exercise, avoid joint injuries\"
    },
    {
        \"name\": \"Chronic Kidney Disease\",
        \"description\": \"Progressive loss of kidney function over time\",
        \"symptoms\": [\"Fatigue\", \"Swelling\", \"Changes in urination\", \"Nausea\"],
        \"treatment\": \"Blood pressure control, dialysis, kidney transplant\",
        \"prevention\": \"Control diabetes and hypertension, healthy lifestyle\"
    },
    {
        \"name\": \"Stroke\",
        \"description\": \"Interruption of blood supply to the brain\",
        \"symptoms\": [\"Sudden numbness\", \"Confusion\", \"Trouble speaking\", \"Vision problems\", \"Severe headache\"],
        \"treatment\": \"Clot-dissolving drugs, mechanical thrombectomy, rehabilitation\",
        \"prevention\": \"Control blood pressure, quit smoking, exercise regularly\"
    },
    {
        \"name\": \"COPD\",
        \"description\": \"Chronic Obstructive Pulmonary Disease affecting breathing\",
        \"symptoms\": [\"Chronic cough\", \"Shortness of breath\", \"Wheezing\", \"Chest tightness\"],
        \"treatment\": \"Bronchodilators, steroids, oxygen therapy, pulmonary rehabilitation\",
        \"prevention\": \"Avoid smoking, reduce exposure to air pollutants\"
    },
    {
        \"name\": \"Rheumatoid Arthritis\",
        \"description\": \"Autoimmune disorder causing joint inflammation\",
        \"symptoms\": [\"Joint pain\", \"Swelling\", \"Morning stiffness\", \"Fatigue\"],
        \"treatment\": \"DMARDs, biologics, corticosteroids, physical therapy\",
        \"prevention\": \"Early diagnosis and treatment to prevent joint damage\"
    },
    {
        \"name\": \"Alzheimer's Disease\",
        \"description\": \"Progressive brain disorder affecting memory and cognitive function\",
        \"symptoms\": [\"Memory loss\", \"Confusion\", \"Difficulty planning\", \"Personality changes\"],
        \"treatment\": \"Cholinesterase inhibitors, memantine, supportive care\",
        \"prevention\": \"Mental stimulation, social engagement, healthy lifestyle\"
    }
]

HEALTH_CONDITIONS = [
    {
        \"name\": \"Obesity\",
        \"severity\": \"Moderate\",
        \"description\": \"Excessive body fat accumulation that presents health risks\",
        \"common_treatments\": [\"Diet modification\", \"Exercise programs\", \"Behavioral therapy\", \"Bariatric surgery\"],
        \"risk_factors\": [\"Sedentary lifestyle\", \"Poor diet\", \"Genetics\", \"Certain medications\"]
    },
    {
        \"name\": \"Anxiety Disorder\",
        \"severity\": \"Moderate\",
        \"description\": \"Mental health condition characterized by excessive worry and fear\",
        \"common_treatments\": [\"Cognitive behavioral therapy\", \"SSRIs\", \"Benzodiazepines\", \"Mindfulness\"],
        \"risk_factors\": [\"Family history\", \"Trauma\", \"Chronic stress\", \"Substance abuse\"]
    },
    {
        \"name\": \"Depression\",
        \"severity\": \"Severe\",
        \"description\": \"Mood disorder causing persistent feelings of sadness and loss of interest\",
        \"common_treatments\": [\"Antidepressants\", \"Psychotherapy\", \"ECT\", \"Lifestyle changes\"],
        \"risk_factors\": [\"Genetics\", \"Life events\", \"Biochemistry\", \"Personality\"]
    },
    {
        \"name\": \"Sleep Apnea\",
        \"severity\": \"Moderate\",
        \"description\": \"Breathing disorder during sleep with repeated interruptions\",
        \"common_treatments\": [\"CPAP therapy\", \"Oral appliances\", \"Surgery\", \"Weight loss\"],
        \"risk_factors\": [\"Obesity\", \"Neck circumference\", \"Smoking\", \"Age\"]
    },
    {
        \"name\": \"Migraine\",
        \"severity\": \"Moderate\",
        \"description\": \"Neurological condition causing severe recurring headaches\",
        \"common_treatments\": [\"Triptans\", \"Preventive medications\", \"Botox injections\", \"Lifestyle modifications\"],
        \"risk_factors\": [\"Genetics\", \"Hormones\", \"Stress\", \"Certain foods\"]
    },
    {
        \"name\": \"Hypothyroidism\",
        \"severity\": \"Mild\",
        \"description\": \"Underactive thyroid gland producing insufficient hormones\",
        \"common_treatments\": [\"Levothyroxine\", \"Regular monitoring\", \"Dietary supplements\"],
        \"risk_factors\": [\"Autoimmune disease\", \"Radiation therapy\", \"Certain medications\", \"Age\"]
    },
    {
        \"name\": \"Anemia\",
        \"severity\": \"Mild\",
        \"description\": \"Deficiency in red blood cells or hemoglobin\",
        \"common_treatments\": [\"Iron supplements\", \"Vitamin B12\", \"Blood transfusions\", \"Dietary changes\"],
        \"risk_factors\": [\"Poor diet\", \"Chronic diseases\", \"Pregnancy\", \"Blood loss\"]
    },
    {
        \"name\": \"Gastroesophageal Reflux Disease\",
        \"severity\": \"Mild\",
        \"description\": \"Chronic acid reflux causing heartburn and irritation\",
        \"common_treatments\": [\"Proton pump inhibitors\", \"H2 blockers\", \"Lifestyle changes\", \"Surgery\"],
        \"risk_factors\": [\"Obesity\", \"Pregnancy\", \"Smoking\", \"Certain foods\"]
    }
]

BLOOD_TYPES = [\"A+\", \"A-\", \"B+\", \"B-\", \"AB+\", \"AB-\", \"O+\", \"O-\"]
GENDERS = [\"Male\", \"Female\", \"Other\"]
DAYS_OF_WEEK = [\"Monday\", \"Tuesday\", \"Wednesday\", \"Thursday\", \"Friday\", \"Saturday\", \"Sunday\"]

ALLERGIES = [
    \"Penicillin\", \"Aspirin\", \"Ibuprofen\", \"Latex\", \"Pollen\",
    \"Peanuts\", \"Shellfish\", \"Dust mites\", \"Pet dander\", \"Sulfa drugs\"
]

MEDICAL_HISTORY = [
    \"Previous heart surgery\", \"Diabetes mellitus\", \"Hypertension\",
    \"Asthma\", \"Chronic back pain\", \"Arthritis\", \"Previous fracture\",
    \"Thyroid disorder\", \"Anemia\", \"Migraine headaches\"
]


async def seed_patients():
    \"\"\"Seed patient data\"\"\"
    print(\"Seeding patients...\")
    patients = []
    
    for name in PATIENT_NAMES:
        patient = {
            \"id\": str(uuid.uuid4()),
            \"name\": name,
            \"age\": random.randint(18, 85),
            \"gender\": random.choice(GENDERS),
            \"contact\": f\"+1-{random.randint(200, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}\",
            \"email\": f\"{name.lower().replace(' ', '.')}@email.com\",
            \"blood_type\": random.choice(BLOOD_TYPES),
            \"allergies\": random.sample(ALLERGIES, random.randint(0, 3)),
            \"medical_history\": random.sample(MEDICAL_HISTORY, random.randint(1, 4)),
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 365))).isoformat()
        }
        patients.append(patient)
    
    await db.patients.insert_many(patients)
    print(f\"✓ Inserted {len(patients)} patients\")
    return patients


async def seed_doctors():
    \"\"\"Seed doctor data\"\"\"
    print(\"Seeding doctors...\")
    doctors = []
    
    for name in DOCTOR_NAMES:
        doctor = {
            \"id\": str(uuid.uuid4()),
            \"name\": name,
            \"specialization\": random.choice(SPECIALIZATIONS),
            \"experience\": random.randint(3, 30),
            \"contact\": f\"+1-{random.randint(200, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}\",
            \"email\": f\"{name.lower().replace(' ', '.').replace('.', '')}@hospital.com\",
            \"availability\": random.sample(DAYS_OF_WEEK, random.randint(4, 6)),
            \"rating\": round(random.uniform(3.5, 5.0), 1),
            \"total_surgeries\": random.randint(50, 500),
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(100, 1000))).isoformat()
        }
        doctors.append(doctor)
    
    await db.doctors.insert_many(doctors)
    print(f\"✓ Inserted {len(doctors)} doctors\")
    return doctors


async def seed_surgeries(patients, doctors):
    \"\"\"Seed surgery data\"\"\"
    print(\"Seeding surgeries...\")
    surgeries = []
    surgeons = [d for d in doctors if \"Surgery\" in d[\"specialization\"]]
    
    if not surgeons:
        surgeons = doctors[:5]  # Use first 5 doctors as surgeons
    
    num_surgeries = min(30, len(patients))
    selected_patients = random.sample(patients, num_surgeries)
    
    statuses = [\"Scheduled\", \"Completed\", \"In Progress\", \"Cancelled\"]
    
    for i, patient in enumerate(selected_patients):
        surgeon = random.choice(surgeons)
        days_offset = random.randint(-60, 60)
        scheduled_date = datetime.now() + timedelta(days=days_offset)
        
        if days_offset < -7:
            status = \"Completed\"
        elif days_offset < 0:
            status = random.choice([\"Completed\", \"Cancelled\"])
        else:
            status = \"Scheduled\"
        
        surgery = {
            \"id\": str(uuid.uuid4()),
            \"patient_id\": patient[\"id\"],
            \"patient_name\": patient[\"name\"],
            \"surgeon_id\": surgeon[\"id\"],
            \"surgeon_name\": surgeon[\"name\"],
            \"surgery_type\": random.choice(SURGERY_TYPES),
            \"scheduled_date\": scheduled_date.strftime(\"%Y-%m-%d\"),
            \"status\": status,
            \"duration_hours\": round(random.uniform(1.0, 8.0), 1),
            \"notes\": f\"Standard {random.choice(['elective', 'emergency', 'scheduled'])} procedure\",
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 90))).isoformat()
        }
        surgeries.append(surgery)
    
    await db.surgeries.insert_many(surgeries)
    print(f\"✓ Inserted {len(surgeries)} surgeries\")
    return surgeries


async def seed_appointments(patients, doctors):
    \"\"\"Seed appointment data\"\"\"
    print(\"Seeding appointments...\")
    appointments = []
    
    num_appointments = min(50, len(patients) * 2)
    
    statuses = [\"Scheduled\", \"Completed\", \"Cancelled\", \"No Show\"]
    times = [\"09:00\", \"10:00\", \"11:00\", \"14:00\", \"15:00\", \"16:00\"]
    reasons = [
        \"Annual checkup\", \"Follow-up visit\", \"New patient consultation\",
        \"Lab results review\", \"Prescription refill\", \"Symptoms evaluation\",
        \"Post-surgery checkup\", \"Specialist referral\", \"Vaccination\",
        \"Physical examination\"
    ]
    
    for i in range(num_appointments):
        patient = random.choice(patients)
        doctor = random.choice(doctors)
        days_offset = random.randint(-30, 30)
        appointment_date = datetime.now() + timedelta(days=days_offset)
        
        if days_offset < -2:
            status = random.choice([\"Completed\", \"Cancelled\", \"No Show\"])
        else:
            status = \"Scheduled\"
        
        appointment = {
            \"id\": str(uuid.uuid4()),
            \"patient_id\": patient[\"id\"],
            \"patient_name\": patient[\"name\"],
            \"doctor_id\": doctor[\"id\"],
            \"doctor_name\": doctor[\"name\"],
            \"appointment_date\": appointment_date.strftime(\"%Y-%m-%d\"),
            \"appointment_time\": random.choice(times),
            \"status\": status,
            \"reason\": random.choice(reasons),
            \"notes\": \"\",
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 60))).isoformat()
        }
        appointments.append(appointment)
    
    await db.appointments.insert_many(appointments)
    print(f\"✓ Inserted {len(appointments)} appointments\")
    return appointments


async def seed_diseases():
    \"\"\"Seed disease data\"\"\"
    print(\"Seeding diseases...\")
    diseases = []
    
    for disease_data in DISEASES:
        disease = {
            \"id\": str(uuid.uuid4()),
            **disease_data,
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 500))).isoformat()
        }
        diseases.append(disease)
    
    await db.diseases.insert_many(diseases)
    print(f\"✓ Inserted {len(diseases)} diseases\")
    return diseases


async def seed_health_conditions():
    \"\"\"Seed health condition data\"\"\"
    print(\"Seeding health conditions...\")
    conditions = []
    
    for condition_data in HEALTH_CONDITIONS:
        condition = {
            \"id\": str(uuid.uuid4()),
            **condition_data,
            \"created_at\": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 500))).isoformat()
        }
        conditions.append(condition)
    
    await db.health_conditions.insert_many(conditions)
    print(f\"✓ Inserted {len(conditions)} health conditions\")
    return conditions


async def clear_all_data():
    \"\"\"Clear all existing data\"\"\"
    print(\"Clearing existing data...\")
    await db.patients.delete_many({})
    await db.doctors.delete_many({})
    await db.surgeries.delete_many({})
    await db.appointments.delete_many({})
    await db.diseases.delete_many({})
    await db.health_conditions.delete_many({})
    print(\"✓ All collections cleared\")


async def main():
    \"\"\"Main seed function\"\"\"
    print(\"\n\" + \"=\"*60)
    print(\"SurgiOp Database Seeding Script\")
    print(\"=\"*60 + \"\n\")
    
    # Clear existing data
    await clear_all_data()
    
    # Seed all data
    patients = await seed_patients()
    doctors = await seed_doctors()
    surgeries = await seed_surgeries(patients, doctors)
    appointments = await seed_appointments(patients, doctors)
    diseases = await seed_diseases()
    conditions = await seed_health_conditions()
    
    print(\"\n\" + \"=\"*60)
    print(\"✓ Database seeding completed successfully!\")
    print(\"=\"*60)
    print(f\"\nSummary:\")
    print(f\"  • {len(patients)} patients\")
    print(f\"  • {len(doctors)} doctors\")
    print(f\"  • {len(surgeries)} surgeries\")
    print(f\"  • {len(appointments)} appointments\")
    print(f\"  • {len(diseases)} diseases\")
    print(f\"  • {len(conditions)} health conditions\")
    print(\"\n\")
    
    # Close connection
    client.close()


if __name__ == \"__main__\":
    asyncio.run(main())
"
Observation: Create successful: /app/backend/seed_data.py
