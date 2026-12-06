-- Run this in your Supabase SQL Editor to create tables and seed sample data

CREATE TABLE IF NOT EXISTS doctors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    hospital VARCHAR(150) NOT NULL,
    location VARCHAR(120) NOT NULL,
    avatar_initials VARCHAR(5) NOT NULL,
    experience_years INT DEFAULT 10,
    consultation_fee VARCHAR(50) DEFAULT 'PHP 1,200',
    education TEXT,
    certifications TEXT,
    languages VARCHAR(150),
    insurance TEXT,
    clinic_hours VARCHAR(150),
    phone VARCHAR(50),
    email VARCHAR(120),
    bio TEXT
);

CREATE TABLE IF NOT EXISTS reviews (
    id SERIAL PRIMARY KEY,
    doctor_id INT REFERENCES doctors(id) ON DELETE CASCADE,
    patient_name VARCHAR(100) NOT NULL,
    rating INT CHECK (rating >= 1 AND rating <= 5) NOT NULL,
    bedside_manner INT CHECK (bedside_manner >= 1 AND bedside_manner <= 5) DEFAULT 5,
    wait_time INT CHECK (wait_time >= 1 AND wait_time <= 5) DEFAULT 5,
    visit_type VARCHAR(50) DEFAULT 'In-Person Visit',
    comment TEXT NOT NULL,
    verified BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS appointments (
    id SERIAL PRIMARY KEY,
    doctor_id INT REFERENCES doctors(id) ON DELETE CASCADE,
    patient_name VARCHAR(120) NOT NULL,
    patient_email VARCHAR(120) NOT NULL,
    patient_phone VARCHAR(50) NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time VARCHAR(30) NOT NULL,
    consultation_mode VARCHAR(30) DEFAULT 'In-Person',
    notes TEXT,
    status VARCHAR(30) DEFAULT 'Confirmed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO doctors (name, specialty, hospital, location, avatar_initials, experience_years, consultation_fee, education, certifications, languages, insurance, clinic_hours, phone, email, bio)
VALUES
('Dr. Clarissa Mendoza, MD', 'Cardiology', 'St. Luke''s Medical Center', 'Quezon City, Metro Manila', 'CM', 14, 'PHP 1,500',
 'MD, University of the Philippines Manila; Fellowship in Interventional Cardiology, Philippine Heart Center',
 'Fellow, Philippine College of Physicians (FPCP); Fellow, Philippine Heart Association (FPHA)',
 'English, Filipino', 'Maxicare, Medicard, Intellicare, PhilHealth',
 'Mon - Fri: 9:00 AM - 4:00 PM', '+63 (02) 8723-0101', 'cmendoza.clinic@vedacare.ph',
 'Specializes in preventive cardiology, hypertension management, and non-invasive cardiac diagnostics with a patient-first approach.'),

('Dr. Rafael Alcantara, MD', 'Dermatology', 'Makati Medical Center', 'Makati City, Metro Manila', 'RA', 9, 'PHP 1,200',
 'MD, University of Santo Tomas; Dermatology Residency, Research Institute for Tropical Medicine',
 'Diplomate, Philippine Dermatological Society (DPDS)',
 'English, Filipino', 'Maxicare, PhilCare, Avega, Cocolife',
 'Tue - Sat: 10:00 AM - 5:00 PM', '+63 (02) 8888-8999', 'ralcantara.derm@vedacare.ph',
 'Focused on medical dermatology, eczema, acne therapeutics, and evidence-based skin barrier restoration.'),

('Dr. Beatriz Soriano, MD', 'Pediatrics', 'The Medical City', 'Pasig City, Metro Manila', 'BS', 16, 'PHP 1,000',
 'MD, Ateneo School of Medicine and Public Health; Pediatric Residency, Philippine Children''s Medical Center',
 'Fellow, Philippine Pediatric Society (FPPS)',
 'English, Filipino, Hokkien', 'Intellicare, Maxicare, Medicard, Kaiser',
 'Mon - Sat: 8:30 AM - 3:30 PM', '+63 (02) 8988-1000', 'bsoriano.pedia@vedacare.ph',
 'Dedicated to newborn care, childhood immunizations, developmental milestones, and compassionate family guidance.'),

('Dr. Lorenzo Villareal, MD', 'Orthopedics & Sports Medicine', 'Asian Hospital and Medical Center', 'Muntinlupa City, Metro Manila', 'LV', 12, 'PHP 1,400',
 'MD, De La Salle Medical and Health Sciences Institute; Sports Medicine Fellowship, Seoul National University Hospital',
 'Fellow, Philippine Orthopaedic Association (FPOA)',
 'English, Filipino', 'Maxicare, Intellicare, ValuCare, Generali',
 'Mon, Wed, Fri: 1:00 PM - 6:00 PM', '+63 (02) 8771-9000', 'lvillareal.ortho@vedacare.ph',
 'Treats athletic injuries, ACL/meniscus rehabilitation, joint pain, and minimally invasive arthroscopic procedures.'),

('Dr. Camille Navarro, MD', 'Internal Medicine & Endocrinology', 'Manila Doctors Hospital', 'Ermita, Manila', 'CN', 11, 'PHP 1,100',
 'MD, Far Eastern University - NRMF; Endocrinology Fellowship, UP-Philippine General Hospital',
 'Fellow, Philippine College of Physicians (FPCP); Philippine Society of Endocrinology, Diabetes and Metabolism',
 'English, Filipino', 'Medicard, Intellicare, EastWest Healthcare, PhilHealth',
 'Tue, Thu, Sat: 9:00 AM - 2:00 PM', '+63 (02) 8558-0888', 'cnavarro.endo@vedacare.ph',
 'Helps patients manage diabetes, thyroid disorders, PCOS, and metabolic wellness through sustainable lifestyle plans.'),

('Dr. Miguelito Reyes, MD', 'Neurology', 'UST Hospital', 'Sampaloc, Manila', 'MR', 18, 'PHP 1,300',
 'MD, University of Santo Tomas; Neurology Residency, UST Hospital',
 'Fellow, Philippine Neurological Association (FPNA)',
 'English, Filipino', 'Maxicare, Medicard, AsianLife, PhilHealth',
 'Mon - Thu: 10:00 AM - 3:00 PM', '+63 (02) 8731-3001', 'mreyes.neuro@vedacare.ph',
 'Experienced in migraine prevention, stroke recovery, neuropathy, and sleep-related neurological conditions.');

INSERT INTO reviews (doctor_id, patient_name, rating, bedside_manner, wait_time, visit_type, comment, verified)
VALUES
(1, 'Andrea D.', 5, 5, 5, 'In-Person Visit', 'Dr. Mendoza explained my ECG and blood pressure plan in plain language without rushing. Very calming presence.', TRUE),
(1, 'Mark Joseph T.', 5, 5, 4, 'Follow-Up', 'Thorough checkup and clear medication breakdown. Clinic staff coordinated my lab requests smoothly.', TRUE),
(2, 'Katrina L.', 5, 5, 5, 'In-Person Visit', 'Finally cleared up my recurring dermatitis after months of trial and error. Practical, affordable prescriptions.', TRUE),
(3, 'Paolo & Jen R.', 5, 5, 5, 'Pediatric Wellness', 'Our toddler never cries during checkups with Dr. Soriano. She answers every parent question with patience.', TRUE),
(4, 'Christianne G.', 5, 5, 5, 'Sports Injury Consult', 'Diagnosed my knee strain accurately and gave a step-by-step rehab timeline so I could return to basketball safely.', TRUE),
(5, 'Marisol V.', 5, 5, 4, 'Telehealth Consult', 'Very structured approach to managing my thyroid levels. Sent digital lab orders right after our call.', TRUE),
(6, 'Roberto S.', 5, 5, 5, 'In-Person Visit', 'Listened carefully to my migraine triggers and adjusted my treatment effectively.', TRUE);
