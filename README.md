<div align="center">

<img src="frontend/assets/aahar-rx-logo.jpg" alt="Aahar-Rx Logo" width="110" />

# Aahar-Rx

**Clinical Food–Drug Interaction, Safe Time-Gap & Smart Routine Guidance System**

[![ANVESHAN 2026](https://img.shields.io/badge/ANVESHAN%202026-Medical%20%26%20Health%20Sciences-166534?style=flat-square)](#)
[![DPDP Act 2023](https://img.shields.io/badge/Privacy-DPDP%20Act%202023%20Compliant-1e40af?style=flat-square)](#privacy-safety--competition-compliance)
[![Rule 3 Anonymity](https://img.shields.io/badge/Blind%20Review-Strictly%20Anonymized-475569?style=flat-square)](#privacy-safety--competition-compliance)
[![Data Sources](https://img.shields.io/badge/Evidence-ICMR--NIN%20IFCT%202017%20%7C%20OpenFDA%20%7C%20DrugBank-0f766e?style=flat-square)](#clinical-data--rule-architecture-member-2)

</div>

> **Clinical Safety Notice:** Aahar-Rx provides timing and dietary guidance only. It **never** advises skipping, altering, or replacing prescribed medication dosages. Any dose or medicine change is made **only by a licensed doctor** through the Doctor Video Consult.

---

## Why Aahar-Rx?

In India, chronic-care and acute-care patients frequently experience therapeutic failure or toxicity from unrecognized **drug–nutrient interactions** rooted in everyday Indian diets — such as taking Levothyroxine with morning masala chai, Iron supplements with polyphenol-rich tea or spinach, or Warfarin with winter *Sarson ka Saag*.

Unlike a generic AI chatbot that only gives static text advice and risks hallucinations, Aahar-Rx combines **deterministic, doctor-verified clinical rules** with three real-world care modules:

| Differentiator | What Generic AI Cannot Do | What Aahar-Rx Does |
| :--- | :--- | :--- |
| **1. Instant Doctor Video Consult with Live Clash Report** | Cannot prescribe or adjust medication dosages in a critical clash. | When a verified **`High-Risk Clash`** is detected, a **"Consult Doctor Now (Video Call)"** pop-up triggers and opens the patient's pre-loaded Food–Medicine Clash Report directly on the doctor's screen (after separate DPDP consent). |
| **2. Smart Pill–Meal Scheduler (Auto-Alarm & Routine Engine)** | Cannot set phone alarms or adapt to late meals. | Generates a **Smart Daily Timeline** from medicine & meal times, fires exact alarms, and automatically shifts dependent medicine alarms if breakfast or a meal runs late. |
| **3. Digital Medicine Box & Auto-Refill Tracker** | Does not know how many tablets remain at home or when they expire. | Extracts **Expiry Date** and **Tablet Count** from the strip scan (with manual fallback), alerts **3 days before run-out**, and provides 1-click **1mg / PharmEasy** reorder deep links. |

---

## App Preview

<div align="center">

| Smart Scan & Confirmation | Pharmacokinetic Absorption Curve |
| :---: | :---: |
| <img src="reports/screenshots/01_scan_en_desktop.png" alt="Aahar-Rx Smart Scan Screen" width="420" /> | <img src="reports/screenshots/04_absorption_curve_desktop.png" alt="Aahar-Rx Absorption Curve" width="420" /> |
| **Instant Doctor Video Consult (High-Risk Clash)** | **Digital Medicine Box & Auto-Refill** |
| <img src="reports/screenshots/07_consult_doctor_popup.png" alt="Consult Doctor Now Pop-up" width="420" /> | <img src="reports/screenshots/08_medicine_box_desktop.png" alt="Digital Medicine Box Screen" width="420" /> |

</div>

---

## System Architecture

```mermaid
flowchart LR
    M1["Member 1: AI & Smart Scan<br/>OpenCV + PaddleOCR/Tesseract + Gemini Vision<br/>Salt, Expiry & Tablet-Count + Meal Confirmation"]
    M2["Member 2: Clinical Rules & Data<br/>ICMR-NIN IFCT 2017 + OpenFDA + DrugBank<br/>verified_rules.json + High-Risk Clash Flags"]
    M4["Member 4: Backend & Safety API<br/>FastAPI + PostgreSQL/Supabase + DPDP Guard<br/>Conflict Engine, Routine Shift, Clash Report & WebRTC"]
    M3["Member 3: App, UX & Language<br/>React 18 PWA + Chart.js PK Curves + ISO QR<br/>EN / HI / MR Voice, Alarms, Medicine Box & Doctor UI"]

    M1 -->|"salt_food_schema.json<br/>(DPDP Pre-Scan Consent)"| M4
    M2 -->|"Doctor-Signed Rules<br/>(High-Risk Triage)"| M4
    M4 -->|"Timetable, Clash Report & Alerts"| M3
```

---

## Repository Structure

```text
Aahar-Rx/
├── app/                                       # FastAPI backend, DPDP consent guard & services (Member 4)
│   ├── api/v1/endpoints.py                    # REST APIs: /consent, /check-conflict, /generate-timetable, /shift-alarm, /clash-report, /medicine-box
│   ├── core/consent_guard.py                  # Dual DPDP Act 2023 consent enforcement (patient processing + doctor share)
│   ├── schemas/clinical.py                    # Pydantic v2 models & mandatory clinical disclaimer
│   └── services/                              # conflict_engine, routine_shift, clash_consult_service, medicine_box_service
├── data/
│   ├── clinical_rules.csv                     # Master tabular clinical rule sheet with High-Risk flags (Member 2)
│   ├── verified_rules.json                    # Doctor-verified JSON rule set with IFCT evidence & swaps (Member 2)
│   ├── indian_brand_to_salt.json              # 53 Indian brands across 11 drug classes (Member 1)
│   └── indian_food_taxonomy.json              # IFCT-aligned Indian dishes & interfering nutrients (Member 1)
├── docs/
│   ├── clinical_rule_documentation.md         # Scientific methodology & biochemical classes (Member 2)
│   ├── doctor_review_packet.md                # Clinical review table, High-Risk confirmation & physician sign-off (Member 2)
│   ├── ghar_ki_rasoi_library.md               # Culturally aligned Indian kitchen-swap library (Member 2)
│   ├── ifct_nutrient_breakdown.md             # ICMR-NIN IFCT 2017 quantitative nutrient evidence (Member 2)
│   ├── realistic_scenarios_validation.md      # Indian patient scenario validation report (Member 2)
│   ├── final_rehearsal_and_qna.md             # Jury Q&A including High-Risk & dose-authority defense (Member 2)
│   ├── member1_pitch_slides.md                # Smart Scan pitch slides & stage demo checklist (Member 1)
│   ├── member3_unslop_audit_and_direction.md  # Unslop 9-pass UI direction & craft audit (Member 3)
│   └── member3_accessibility_and_pitch_slides.md # Wireframes, elderly audit & UI slides (Member 3)
├── frontend/                                  # Installable React 18 PWA + Chart.js 4 + ISO QR + EN/HI/MR MP3 voice (Member 3)
├── reports/                                   # Accuracy benchmarks, visual recovery & headless Chromium screenshots
├── schemas/
│   └── salt_food_schema.json                  # Draft 2020-12 JSON Schema contract (Member 1 -> Member 2/4)
├── scripts/
│   ├── convert_and_validate.py                # CSV-to-JSON validator enforcing High-Risk Clash & citations (Member 2)
│   ├── run_clinical_scenarios.py              # 9-scenario clinical & High-Risk gating validator (Member 2)
│   ├── test_conflict_engine.py                # Reference conflict & timetable prototype (Member 2)
│   ├── run_benchmarks_and_assets.py           # Smart Scan benchmark & visual generator (Member 1)
│   ├── demo_rehearsal.py                      # Smart Scan live demo rehearsal runner (Member 1)
│   ├── generate_member3_assets.py             # EN/HI/MR translations, PK curves & TTS MP3 generator (Member 3)
│   ├── serve_member3_pwa.py                   # Offline-first React PWA preview server (Member 3)
│   └── demo_rehearsal_member3.py              # UI, Absorption Curve, Voice & QR rehearsal runner (Member 3)
├── src/
│   ├── aahar_scan/                            # AI & Smart Scan Python package (Member 1)
│   └── aahar_ux/                              # Localization (EN/HI/MR), Bateman PK curves & voice scripts (Member 3)
├── tests/                                     # Automated API, CV/OCR, Vision, UX, Localization & Contract test suites
├── schema.sql                                 # PostgreSQL / Supabase schema (including medicine_box, alarms, clash_report)
├── pyproject.toml                             # Project & pytest configuration
└── requirements.txt                           # Python dependencies
```

---

## Module Breakdown & Quickstart

### 1. AI & Smart Scan (`Member 1`)
- **OpenCV Quality & Recovery** ([preprocessing.py](src/aahar_scan/preprocessing.py)): Blur, glare, lighting, and contrast gating with curved-foil flattening, CLAHE, and rotation recovery.
- **Multi-Engine Strip OCR & Resolution** ([ocr_engines.py](src/aahar_scan/ocr_engines.py), [salt_resolver.py](src/aahar_scan/salt_resolver.py)): `RapidOcrEngine` (PaddleOCR PP-OCRv4 ONNX), `WindowsNativeOcrEngine`, and optional Tesseract; resolves Indian brands to active salts plus same-pass **Expiry Date (`YYYY-MM`) & Tablet Count** extraction with manual fallback.
- **Meal Vision & Mandatory Confirmation** ([meal_vision.py](src/aahar_scan/meal_vision.py), [pipeline.py](src/aahar_scan/pipeline.py)): Gemini 2.5 Flash structured JSON meal detection (with offline fallback) and user confirmation before exporting a schema-validated `ConfirmedScanBundle`.

```powershell
python -m pip install -r requirements.txt
# Optional: enable live Gemini 2.5 Flash Meal Vision
$env:GEMINI_API_KEY="your-api-key"

python scripts/run_benchmarks_and_assets.py
python scripts/demo_rehearsal.py
```

### 2. Clinical Rules & Data (`Member 2`)
Deterministic, citation-backed pharmacokinetic and pharmacodynamic rules grounded in **ICMR–NIN IFCT 2017**, **OpenFDA Drug Labels**, and **DrugBank** monographs, with doctor-confirmed **`high_risk_clash`** flags so the *Consult Doctor Now* pop-up triggers **only** on genuine high-risk scenarios (zero false alarms, zero missed).

| Rule ID | Drug Class & Active Salts | Conflicting Indian Foods | Severity | High-Risk Clash | Safe Time Gap (Before / After) | "Ghar-Ki-Rasoi" Kitchen Swap |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `RULE-THY-001` | **Thyroid:** Levothyroxine Sodium | Masala Chai with Milk, Dahi, Milk, Soya Vadi | `HIGH` | **YES** | `1.0h` / `4.0h` | Lukewarm water with lemon (defer chai 60 min) |
| `RULE-IRO-002` | **Iron:** Ferrous Ascorbate / Sulphate / Fumarate | Masala Chai, Filter Coffee, Palak Paneer, Bran Roti | `HIGH` | **YES** | `1.0h` / `2.0h` | Fresh Nimbu Pani or Amla Juice (Vitamin C) |
| `RULE-ANT-003` | **Fluoroquinolones:** Ciprofloxacin / Levofloxacin / Ofloxacin | Milk, Chaas / Buttermilk, Dahi, Paneer | `HIGH` | **YES** | `2.0h` / `4.0h` | Jaljeera, Coconut Water, or clear Veg Shorba |
| `RULE-BLD-004` | **Anticoagulants:** Warfarin / Acenocoumarol | Sarson ka Saag, Palak Paneer, Methi, Green Chutney | `HIGH` | **YES** | Consistent baseline | Lauki (Bottle Gourd) or Bhindi sabzi |
| `RULE-HTN-005` | **CCBs:** Amlodipine / Nifedipine / Felodipine | Mosambi (Sweet Lime) Juice, Pomelo | `MODERATE` | No | `4.0h` / `12.0h` | Tender Coconut Water or Fresh Apple slices |
| `RULE-DIA-006` | **Biguanides:** Metformin Hydrochloride | Sweets (Gulab Jamun), Sweetened Chai, Empty Stomach | `MODERATE` | No | `0.0h` / `0.1h` | Mid-meal with high-fiber Dal + Sabzi + Roti |
| `RULE-HYP-007` | **ACEi / ARBs:** Telmisartan / Losartan / Enalapril / Ramipril | Sendha Namak (KCl salt), Excess Coconut Water | `MODERATE` | No | `2.0h` / `2.0h` | Standard iodized salt (<5g/day) + Spiced Chaas |
| `RULE-LIP-008` | **Statins:** Atorvastatin / Simvastatin / Rosuvastatin | Pomelo / Citrus Juice, Deep-fried Vanaspati snacks | `MODERATE` | No | `2.0h` / `4.0h` | Whole orange / Apple slices + Roasted Makhana |

```powershell
# Validate CSV schema, High-Risk flags & citations
python scripts/convert_and_validate.py --validate-only

# Run all 9 clinical & High-Risk gating scenarios
python scripts/run_clinical_scenarios.py

# Run Member 2 contract, High-Risk gating & Rule 3 anonymity tests
python -m pytest -q tests/test_member2_contract_and_compliance.py
```

### 3. App, UX & Language (`Member 3`)
Installable React 18 PWA styled with an elderly-friendly high-contrast palette (`18px` large-print mode, `>= 48px` touch targets, Chart.js 4 12-hour pharmacokinetic absorption curves, ISO 18004 SVG QR Health Pass) with **English / Hindi (`हिन्दी`) / Marathi (`मराठी`)** UI and 30 neural MP3 voice reminders.

```powershell
python scripts/generate_member3_assets.py --skip-tts
python scripts/demo_rehearsal_member3.py
python scripts/serve_member3_pwa.py --port 8030
# Open http://127.0.0.1:8030/
```

### 4. Backend, Safety & Pitch (`Member 4`)
FastAPI service ([app/main.py](app/main.py), [app/api/v1/endpoints.py](app/api/v1/endpoints.py)) backed by [schema.sql](schema.sql) with:
- **DPDP Act 2023 Dual-Consent Guard** ([consent_guard.py](app/core/consent_guard.py)): Enforces explicit `PATIENT_PROCESSING` consent before clinical analysis and separate `DOCTOR_SHARE` consent before sharing a Clash Report.
- **Routine Shift Engine** ([routine_shift.py](app/services/routine_shift.py)): Recalculates pill alarms automatically when a meal is delayed.
- **Clash Report & WebRTC Consult** ([clash_consult_service.py](app/services/clash_consult_service.py)) and **Medicine Box Tracker** ([medicine_box_service.py](app/services/medicine_box_service.py)) with 3-day low-stock alerts and 1mg/PharmEasy deep links.

```powershell
uvicorn app.main:app --reload
```

---

## Privacy, Safety & Competition Compliance

- **Clinical Safety Boundary:** Aahar-Rx provides dietary timing and kitchen-swap guidance only. Dose or regimen modifications are performed solely by a licensed physician.
- **DPDP Act 2023:** Explicit user consent is captured before processing prescription or meal images (ephemeral in-memory processing, no raw images retained), and separate consent is required before sharing a Clash Report with a doctor.
- **ANVESHAN 2026 Rule 3 (Strict Anonymity):** All code, documentation, UI screens, and demo accounts exclude personal student names, mentor names, and institution names/logos.
