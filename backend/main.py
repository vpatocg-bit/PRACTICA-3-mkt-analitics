"""
Backend API Universitaria - CONVERSION LAB v2.0
Servicios REST para evaluación formativa, motor numérico, semántico,
simulación de UTMs y escenarios económicos con contribución incremental.
"""

import os
import json
from typing import Dict, Any, List, Optional
from fastapi import FastAPI, HTTPException, Body, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

try:
    from backend.evaluation.numeric_engine import (
        validate_student_calculation,
        calculate_ground_truth,
        validate_funnel_quantities,
        calculate_scenario_economics,
        get_full_metrics_matrix,
        REFERENCE_METRICS,
        GROUND_TRUTH_DATA
    )
    from backend.evaluation.semantic_engine import evaluate_argument, detect_filler_or_gibberish
except ImportError:
    from evaluation.numeric_engine import (
        validate_student_calculation,
        calculate_ground_truth,
        validate_funnel_quantities,
        calculate_scenario_economics,
        get_full_metrics_matrix,
        REFERENCE_METRICS,
        GROUND_TRUTH_DATA
    )
    from evaluation.semantic_engine import evaluate_argument, detect_filler_or_gibberish

app = FastAPI(
    title="CONVERSION LAB API v2.0",
    description="Backend analítico y evaluativo para el simulador de optimización del embudo de conversión digital",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "DATOS_SIMULACION_CONVERSION.json")
RUBRICS_FILE = os.path.join(BASE_DIR, "evaluation", "rubrics.json")
TEACHER_PIN = "1628"


# --- MODELOS DE DATOS PYDANTIC ---
class NumericSubmission(BaseModel):
    metric_key: str
    channel: str
    num_var: str
    den_var: str
    factor: float
    student_value: float


class SemanticSubmission(BaseModel):
    text: str
    context: Optional[str] = None
    min_numbers_required: int = 2


class FunnelSubmission(BaseModel):
    channel: str = "Total"
    stages: Dict[str, int]


class UtmSimulationRequest(BaseModel):
    url_base: str
    utm_source: str
    utm_medium: str
    utm_campaign: str
    utm_content: Optional[str] = None


class ScenarioParameters(BaseModel):
    sessions: int = 4500
    wa_rate: float = 20.0
    conv_rate: float = 40.0
    qual_rate: float = 50.0
    close_rate: float = 30.0
    unit_price: float = 25.0
    unit_variable_cost: float = 10.0
    intervention_cost: float = 0.0


class TeacherAuthRequest(BaseModel):
    pin: str


# --- ENDPOINTS ---
@app.get("/")
def root():
    return {
        "simulator": "CONVERSION LAB v2.0",
        "company": "Dulces Andinos Riobamba",
        "subject": "Octavo Semestre de Marketing - Gestión Analítica de Activos Digitales",
        "version": "2.0.0",
        "status": "online"
    }


@app.get("/api/data")
def get_simulation_data():
    if not os.path.exists(DATA_FILE):
        raise HTTPException(status_code=404, detail="Dataset de simulación no encontrado.")
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


@app.get("/api/rubrics")
def get_rubrics():
    if not os.path.exists(RUBRICS_FILE):
        raise HTTPException(status_code=404, detail="Archivo de rúbricas no encontrado.")
    with open(RUBRICS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


@app.post("/api/evaluate/numeric")
def evaluate_numeric(submission: NumericSubmission):
    return validate_student_calculation(submission.model_dump())


@app.post("/api/evaluate/semantic")
def evaluate_semantic(submission: SemanticSubmission):
    return evaluate_argument(submission.text, submission.context, submission.min_numbers_required)


@app.post("/api/evaluate/funnel")
def evaluate_funnel(submission: FunnelSubmission):
    return validate_funnel_quantities(submission.channel, submission.stages)


@app.post("/api/simulate/utm")
def simulate_utm_execution(req: UtmSimulationRequest):
    """
    Laboratorio UTM: Permite ejecutar un enlace de prueba y observar en tiempo real
    el registro simulado en GA4 y la transferencia hacia WhatsApp.
    """
    valid_source = bool(req.utm_source.strip())
    valid_medium = bool(req.utm_medium.strip())
    valid_campaign = bool(req.utm_campaign.strip())

    import random
    session_id = f"TEST-SES-{random.randint(10000, 99999)}"
    journey_id = f"TEST-JRN-{random.randint(1000, 9999)}"
    contact_code = f"TEST-C{random.randint(100, 999)}"

    full_url = req.url_base
    params = []
    if req.utm_source: params.append(f"utm_source={req.utm_source}")
    if req.utm_medium: params.append(f"utm_medium={req.utm_medium}")
    if req.utm_campaign: params.append(f"utm_campaign={req.utm_campaign}")
    if req.utm_content: params.append(f"utm_content={req.utm_content}")
    if params:
        full_url += "?" + "&".join(params)

    return {
        "status": "success",
        "executed_url": full_url,
        "is_well_tagged": (valid_source and valid_medium and valid_campaign),
        "simulated_ga4_hit": {
            "session_id": session_id,
            "journey_id": journey_id,
            "source_medium": f"{req.utm_source} / {req.utm_medium}",
            "campaign": req.utm_campaign,
            "events_fired": ["session_start", "page_view", "user_engagement", "click_whatsapp"],
            "click_whatsapp_detected": True
        },
        "simulated_whatsapp_link": {
            "contact_code": contact_code,
            "prefilled_message": f"Hola Dulces Andinos, me interesa la promoción vista en {req.utm_source} ({req.utm_campaign}) [Ref: {contact_code}]",
            "attribution_guaranteed": (valid_source and valid_campaign)
        }
    }


@app.post("/api/scenarios")
def compute_scenarios(params: ScenarioParameters):
    sess = params.sessions
    wa_clicks = round(sess * (params.wa_rate / 100.0))
    convs = round(wa_clicks * (params.conv_rate / 100.0))
    qual = round(convs * (params.qual_rate / 100.0))
    sales = round(qual * (params.close_rate / 100.0))

    econ = calculate_scenario_economics(
        baseline_sales=54,
        baseline_revenue=1350.0,
        projected_sales=sales,
        intervention_cost=params.intervention_cost,
        unit_price=params.unit_price,
        unit_variable_cost=params.unit_variable_cost,
        initial_ad_spend=600.0
    )

    return {
        "funnel_projected": {
            "sessions": sess,
            "wa_clicks": wa_clicks,
            "conversations": convs,
            "qualified": qual,
            "sales": sales
        },
        "economics": econ
    }


@app.post("/api/teacher/auth")
def teacher_auth(req: TeacherAuthRequest):
    if req.pin == TEACHER_PIN:
        return {
            "authorized": True,
            "metrics_matrix": get_full_metrics_matrix(),
            "ground_truth": GROUND_TRUTH_DATA
        }
    return {"authorized": False, "message": "PIN docente incorrecto"}


@app.post("/api/grade")
def grade_full_submission(payload: Dict[str, Any] = Body(...)):
    """
    Evalúa integralmente la entrega del estudiante sobre 100 puntos didácticos
    y 10.0 puntos académicos, con verificación rigurosa de cada dimensión.
    """
    scores = {}

    # Etapa 1: Empresa y Objetivos (15 pts)
    hyp_text = payload.get("hypothesis", "")
    plan_text = payload.get("analysis_plan", "")
    sem_hyp = evaluate_argument(hyp_text + " " + plan_text, min_numbers_required=1)
    scores["stage_1"] = round(sem_hyp["score"] * 15.0, 1)

    # Etapa 2: Seguimiento, Atribución y Calidad (15 pts)
    utm_executed = payload.get("utm_executed", False)
    clean_notes = payload.get("cleansing_log", "")
    sem_clean = evaluate_argument(clean_notes, min_numbers_required=2)
    stg2_score = (5.0 if utm_executed else 0.0) + (sem_clean["score"] * 10.0)
    scores["stage_2"] = round(stg2_score, 1)

    # Etapa 3: Construcción Multi-Embudo (15 pts)
    funnels_submitted = payload.get("funnels", {})
    stg3_score = 0.0
    for ch_name in ["Total", "Facebook", "Instagram", "TikTok", "Google Ads"]:
        stg_data = funnels_submitted.get(ch_name, {})
        if stg_data:
            res = validate_funnel_quantities(ch_name, stg_data)
            stg3_score += (res["accuracy"] * 3.0)
    scores["stage_3"] = round(min(15.0, stg3_score), 1)

    # Etapa 4: Laboratorio de Métricas (20 pts)
    calculations = payload.get("calculations", [])
    valid_calcs = sum(1 for c in calculations if validate_student_calculation(c).get("valid"))
    calcs_score = min(20.0, valid_calcs * (20.0 / 12.0))
    scores["stage_4"] = round(calcs_score, 1)

    # Etapa 5: Diagnóstico y Decisiones Estratégicas (20 pts)
    diag_text = payload.get("diagnosis_text", "")
    sem_diag = evaluate_argument(diag_text, min_numbers_required=2)
    budget = payload.get("budget_allocation", {})
    budget_sum = sum(budget.values()) if isinstance(budget, dict) else 0.0
    budget_ok = (abs(budget_sum - 300.0) <= 0.01)
    stg5_score = (sem_diag["score"] * 12.0) + (8.0 if budget_ok and len(budget) >= 2 else 3.0)
    scores["stage_5"] = round(min(20.0, stg5_score), 1)

    # Etapa 6: Simulación e Informe (15 pts)
    rec_text = payload.get("recommendation_text", "")
    sem_rec = evaluate_argument(rec_text, min_numbers_required=2)
    scores["stage_6"] = round(sem_rec["score"] * 15.0, 1)

    total_100 = sum(scores.values())
    grade_10 = round(total_100 / 10.0, 2)

    return {
        "student": payload.get("student_name", "Estudiante"),
        "group": payload.get("group_name", "Grupo General"),
        "scores_100": scores,
        "total_score_100": round(total_100, 1),
        "grade_academic_10": grade_10,
        "valid_calculations_count": valid_calcs,
        "status": "Evaluación Formativa Completada"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
