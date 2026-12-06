import os
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "vedacare-dev-secret-2026")

DATABASE_URL = os.getenv("DATABASE_URL")

FALLBACK_DOCTORS = [
    {
        "id": 1,
        "name": "Dr. Clarissa Mendoza, MD",
        "specialty": "Cardiology",
        "hospital": "St. Luke's Medical Center",
        "location": "Quezon City, Metro Manila",
        "avatar_initials": "CM",
        "experience_years": 14,
        "consultation_fee": "PHP 1,500",
        "education": "MD, University of the Philippines Manila; Fellowship in Interventional Cardiology, Philippine Heart Center",
        "certifications": "Fellow, Philippine College of Physicians (FPCP); Fellow, Philippine Heart Association (FPHA)",
        "languages": "English, Filipino",
        "insurance": "Maxicare, Medicard, Intellicare, PhilHealth",
        "clinic_hours": "Mon - Fri: 9:00 AM - 4:00 PM",
        "phone": "+63 (02) 8723-0101",
        "email": "cmendoza.clinic@vedacare.ph",
        "bio": "Specializes in preventive cardiology, hypertension management, and non-invasive cardiac diagnostics with a patient-first approach."
    },
    {
        "id": 2,
        "name": "Dr. Rafael Alcantara, MD",
        "specialty": "Dermatology",
        "hospital": "Makati Medical Center",
        "location": "Makati City, Metro Manila",
        "avatar_initials": "RA",
        "experience_years": 9,
        "consultation_fee": "PHP 1,200",
        "education": "MD, University of Santo Tomas; Dermatology Residency, Research Institute for Tropical Medicine",
        "certifications": "Diplomate, Philippine Dermatological Society (DPDS)",
        "languages": "English, Filipino",
        "insurance": "Maxicare, PhilCare, Avega, Cocolife",
        "clinic_hours": "Tue - Sat: 10:00 AM - 5:00 PM",
        "phone": "+63 (02) 8888-8999",
        "email": "ralcantara.derm@vedacare.ph",
        "bio": "Focused on medical dermatology, eczema, acne therapeutics, and evidence-based skin barrier restoration."
    },
    {
        "id": 3,
        "name": "Dr. Beatriz Soriano, MD",
        "specialty": "Pediatrics",
        "hospital": "The Medical City",
        "location": "Pasig City, Metro Manila",
        "avatar_initials": "BS",
        "experience_years": 16,
        "consultation_fee": "PHP 1,000",
        "education": "MD, Ateneo School of Medicine and Public Health; Pediatric Residency, Philippine Children's Medical Center",
        "certifications": "Fellow, Philippine Pediatric Society (FPPS)",
        "languages": "English, Filipino, Hokkien",
        "insurance": "Intellicare, Maxicare, Medicard, Kaiser",
        "clinic_hours": "Mon - Sat: 8:30 AM - 3:30 PM",
        "phone": "+63 (02) 8988-1000",
        "email": "bsoriano.pedia@vedacare.ph",
        "bio": "Dedicated to newborn care, childhood immunizations, developmental milestones, and compassionate family guidance."
    },
    {
        "id": 4,
        "name": "Dr. Lorenzo Villareal, MD",
        "specialty": "Orthopedics & Sports Medicine",
        "hospital": "Asian Hospital and Medical Center",
        "location": "Muntinlupa City, Metro Manila",
        "avatar_initials": "LV",
        "experience_years": 12,
        "consultation_fee": "PHP 1,400",
        "education": "MD, De La Salle Medical and Health Sciences Institute; Sports Medicine Fellowship, Seoul National University Hospital",
        "certifications": "Fellow, Philippine Orthopaedic Association (FPOA)",
        "languages": "English, Filipino",
        "insurance": "Maxicare, Intellicare, ValuCare, Generali",
        "clinic_hours": "Mon, Wed, Fri: 1:00 PM - 6:00 PM",
        "phone": "+63 (02) 8771-9000",
        "email": "lvillareal.ortho@vedacare.ph",
        "bio": "Treats athletic injuries, ACL/meniscus rehabilitation, joint pain, and minimally invasive arthroscopic procedures."
    },
    {
        "id": 5,
        "name": "Dr. Camille Navarro, MD",
        "specialty": "Internal Medicine & Endocrinology",
        "hospital": "Manila Doctors Hospital",
        "location": "Ermita, Manila",
        "avatar_initials": "CN",
        "experience_years": 11,
        "consultation_fee": "PHP 1,100",
        "education": "MD, Far Eastern University - NRMF; Endocrinology Fellowship, UP-Philippine General Hospital",
        "certifications": "Fellow, Philippine College of Physicians (FPCP); Philippine Society of Endocrinology, Diabetes and Metabolism",
        "languages": "English, Filipino",
        "insurance": "Medicard, Intellicare, EastWest Healthcare, PhilHealth",
        "clinic_hours": "Tue, Thu, Sat: 9:00 AM - 2:00 PM",
        "phone": "+63 (02) 8558-0888",
        "email": "cnavarro.endo@vedacare.ph",
        "bio": "Helps patients manage diabetes, thyroid disorders, PCOS, and metabolic wellness through sustainable lifestyle plans."
    },
    {
        "id": 6,
        "name": "Dr. Miguelito Reyes, MD",
        "specialty": "Neurology",
        "hospital": "UST Hospital",
        "location": "Sampaloc, Manila",
        "avatar_initials": "MR",
        "experience_years": 18,
        "consultation_fee": "PHP 1,300",
        "education": "MD, University of Santo Tomas; Neurology Residency, UST Hospital",
        "certifications": "Fellow, Philippine Neurological Association (FPNA)",
        "languages": "English, Filipino",
        "insurance": "Maxicare, Medicard, AsianLife, PhilHealth",
        "clinic_hours": "Mon - Thu: 10:00 AM - 3:00 PM",
        "phone": "+63 (02) 8731-3001",
        "email": "mreyes.neuro@vedacare.ph",
        "bio": "Experienced in migraine prevention, stroke recovery, neuropathy, and sleep-related neurological conditions."
    }
]

FALLBACK_REVIEWS = [
    {"id": 1, "doctor_id": 1, "patient_name": "Andrea D.", "rating": 5, "bedside_manner": 5, "wait_time": 5, "visit_type": "In-Person Visit", "comment": "Dr. Mendoza explained my ECG and blood pressure plan in plain language without rushing. Very calming presence.", "verified": True, "created_at": "2026-11-12"},
    {"id": 2, "doctor_id": 1, "patient_name": "Mark Joseph T.", "rating": 5, "bedside_manner": 5, "wait_time": 4, "visit_type": "Follow-Up", "comment": "Thorough checkup and clear medication breakdown. Clinic staff coordinated my lab requests smoothly.", "verified": True, "created_at": "2026-11-20"},
    {"id": 3, "doctor_id": 2, "patient_name": "Katrina L.", "rating": 5, "bedside_manner": 5, "wait_time": 5, "visit_type": "In-Person Visit", "comment": "Finally cleared up my recurring dermatitis after months of trial and error. Practical, affordable prescriptions.", "verified": True, "created_at": "2026-11-18"},
    {"id": 4, "doctor_id": 3, "patient_name": "Paolo & Jen R.", "rating": 5, "bedside_manner": 5, "wait_time": 5, "visit_type": "Pediatric Wellness", "comment": "Our toddler never cries during checkups with Dr. Soriano. She answers every parent question with patience.", "verified": True, "created_at": "2026-11-24"},
    {"id": 5, "doctor_id": 4, "patient_name": "Christianne G.", "rating": 5, "bedside_manner": 5, "wait_time": 5, "visit_type": "Sports Injury Consult", "comment": "Diagnosed my knee strain accurately and gave a step-by-step rehab timeline so I could return to basketball safely.", "verified": True, "created_at": "2026-11-28"},
    {"id": 6, "doctor_id": 5, "patient_name": "Marisol V.", "rating": 5, "bedside_manner": 5, "wait_time": 4, "visit_type": "Telehealth Consult", "comment": "Very structured approach to managing my thyroid levels. Sent digital lab orders right after our call.", "verified": True, "created_at": "2026-11-29"},
    {"id": 7, "doctor_id": 6, "patient_name": "Roberto S.", "rating": 5, "bedside_manner": 5, "wait_time": 5, "visit_type": "In-Person Visit", "comment": "Listened carefully to my migraine triggers and adjusted my treatment effectively.", "verified": True, "created_at": "2026-12-01"}
]

FALLBACK_APPOINTMENTS = []


def get_db_connection():
    if not DATABASE_URL:
        return None
    try:
        import psycopg2
        from psycopg2.extras import RealDictCursor
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        return conn
    except Exception as e:
        print(f"[DB Warning] Falling back to local memory store: {e}")
        return None


def enrich_doctors(doctors, reviews):
    enriched = []
    for doc in doctors:
        d = dict(doc)
        doc_reviews = [r for r in reviews if r["doctor_id"] == d["id"]]
        count = len(doc_reviews)
        avg = round(sum(r["rating"] for r in doc_reviews) / count, 1) if count else 5.0
        d["review_count"] = count
        d["rating"] = avg
        d["reviews"] = doc_reviews
        enriched.append(d)
    return enriched


@app.route("/")
def index():
    conn = get_db_connection()
    db_mode = "Supabase PostgreSQL Connected" if conn else "Local Preview Mode (Set DATABASE_URL for Supabase)"
    if conn:
        conn.close()
    return render_template("index.html", db_mode=db_mode)


@app.route("/api/doctors", methods=["GET"])
def api_doctors():
    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM doctors ORDER BY id ASC;")
            doctors = cur.fetchall()
            cur.execute("SELECT id, doctor_id, patient_name, rating, bedside_manner, wait_time, visit_type, comment, verified, TO_CHAR(created_at, 'YYYY-MM-DD') AS created_at FROM reviews ORDER BY id DESC;")
            reviews = cur.fetchall()
            cur.close()
            conn.close()
            return jsonify({"doctors": enrich_doctors(doctors, reviews), "source": "supabase"})
        except Exception as e:
            print(f"[Query Error] {e}")
            conn.close()

    return jsonify({"doctors": enrich_doctors(FALLBACK_DOCTORS, FALLBACK_REVIEWS), "source": "local"})


@app.route("/api/reviews", methods=["POST"])
def api_add_review():
    data = request.get_json(force=True)
    doctor_id = int(data.get("doctor_id", 1))
    patient_name = (data.get("patient_name") or "Verified Patient").strip()
    rating = max(1, min(5, int(data.get("rating", 5))))
    bedside_manner = max(1, min(5, int(data.get("bedside_manner", 5))))
    wait_time = max(1, min(5, int(data.get("wait_time", 5))))
    visit_type = (data.get("visit_type") or "In-Person Visit").strip()
    comment = (data.get("comment") or "").strip()

    if not comment:
        return jsonify({"error": "Review comment is required."}), 400

    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO reviews (doctor_id, patient_name, rating, bedside_manner, wait_time, visit_type, comment, verified)
                VALUES (%s, %s, %s, %s, %s, %s, %s, TRUE)
                RETURNING id, doctor_id, patient_name, rating, bedside_manner, wait_time, visit_type, comment, verified, TO_CHAR(created_at, 'YYYY-MM-DD') AS created_at;
                """,
                (doctor_id, patient_name, rating, bedside_manner, wait_time, visit_type, comment)
            )
            new_review = dict(cur.fetchone())
            conn.commit()
            cur.close()
            conn.close()
            return jsonify({"message": "Review saved to Supabase!", "review": new_review}), 201
        except Exception as e:
            conn.close()
            return jsonify({"error": str(e)}), 500

    new_review = {
        "id": len(FALLBACK_REVIEWS) + 1,
        "doctor_id": doctor_id,
        "patient_name": patient_name,
        "rating": rating,
        "bedside_manner": bedside_manner,
        "wait_time": wait_time,
        "visit_type": visit_type,
        "comment": comment,
        "verified": True,
        "created_at": datetime.now().strftime("%Y-%m-%d")
    }
    FALLBACK_REVIEWS.insert(0, new_review)
    return jsonify({"message": "Review added!", "review": new_review}), 201


@app.route("/api/appointments", methods=["POST"])
def api_book_appointment():
    data = request.get_json(force=True)
    doctor_id = int(data.get("doctor_id", 1))
    patient_name = (data.get("patient_name") or "").strip()
    patient_email = (data.get("patient_email") or "").strip()
    patient_phone = (data.get("patient_phone") or "").strip()
    appointment_date = (data.get("appointment_date") or "").strip()
    appointment_time = (data.get("appointment_time") or "").strip()
    consultation_mode = (data.get("consultation_mode") or "In-Person").strip()
    notes = (data.get("notes") or "").strip()

    if not all([patient_name, patient_email, patient_phone, appointment_date, appointment_time]):
        return jsonify({"error": "Please fill in all required appointment fields."}), 400

    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO appointments (doctor_id, patient_name, patient_email, patient_phone, appointment_date, appointment_time, consultation_mode, notes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id;
                """,
                (doctor_id, patient_name, patient_email, patient_phone, appointment_date, appointment_time, consultation_mode, notes)
            )
            appt_id = cur.fetchone()["id"]
            conn.commit()
            cur.close()
            conn.close()
            return jsonify({"message": "Appointment confirmed in Supabase!", "reference_id": f"VC-{1000 + appt_id}"}), 201
        except Exception as e:
            conn.close()
            return jsonify({"error": str(e)}), 500

    appt_id = len(FALLBACK_APPOINTMENTS) + 1
    FALLBACK_APPOINTMENTS.append({
        "id": appt_id,
        "doctor_id": doctor_id,
        "patient_name": patient_name,
        "patient_email": patient_email,
        "patient_phone": patient_phone,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time,
        "consultation_mode": consultation_mode,
        "notes": notes
    })
    return jsonify({"message": "Appointment confirmed!", "reference_id": f"VC-{1000 + appt_id}"}), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)
