"""
Motor de Evaluación Numérica Universitaria - CONVERSION LAB v2.0
Gestiona validaciones matemáticas, tolerancias, divisiones seguras,
matrices multi-canal, verificación de embudos y modelos de contribución incremental.
"""

from typing import Dict, Any, Optional, List, Tuple
import math

REFERENCE_METRICS = {
    "ctr": {
        "name": "CTR (Click-Through Rate)",
        "formula": "(clics / impresiones) * 100",
        "numerator": "clicks",
        "denominator": "impressions",
        "factor": 100.0,
        "unit": "%",
        "category": "Adquisición"
    },
    "cpc": {
        "name": "CPC (Costo por Clic)",
        "formula": "inversion / clics",
        "numerator": "cost",
        "denominator": "clicks",
        "factor": 1.0,
        "unit": "$",
        "category": "Eficiencia Publicitaria"
    },
    "cpm": {
        "name": "CPM (Costo por Mil Impresiones)",
        "formula": "(inversion / impresiones) * 1000",
        "numerator": "cost",
        "denominator": "impressions",
        "factor": 1000.0,
        "unit": "$",
        "category": "Eficiencia Publicitaria"
    },
    "landing_arrival_rate": {
        "name": "Tasa de llegada a landing",
        "formula": "(sesiones_atribuidas / clics) * 100",
        "numerator": "attributed_sessions",
        "denominator": "clicks",
        "factor": 100.0,
        "unit": "%",
        "category": "Transición Técnica"
    },
    "wa_click_rate": {
        "name": "Tasa de clic a WhatsApp",
        "formula": "(sesiones_con_clic_wa / sesiones_atribuidas) * 100",
        "numerator": "whatsapp_button_clicks",
        "denominator": "attributed_sessions",
        "factor": 100.0,
        "unit": "%",
        "category": "Activación en Landing"
    },
    "conversation_rate": {
        "name": "Tasa de conversación efectiva",
        "formula": "(conversaciones_atribuidas / sesiones_con_clic_wa) * 100",
        "numerator": "attributed_conversations",
        "denominator": "whatsapp_button_clicks",
        "factor": 100.0,
        "unit": "%",
        "category": "Contacto Efectivo"
    },
    "qualification_rate": {
        "name": "Tasa de calificación",
        "formula": "(oportunidades_calificadas / conversaciones_atribuidas) * 100",
        "numerator": "qualified_leads",
        "denominator": "attributed_conversations",
        "factor": 100.0,
        "unit": "%",
        "category": "Calificación Comercial"
    },
    "closing_rate": {
        "name": "Tasa de cierre de ventas",
        "formula": "(ventas_atribuidas / oportunidades_calificadas) * 100",
        "numerator": "attributed_sales",
        "denominator": "qualified_leads",
        "factor": 100.0,
        "unit": "%",
        "category": "Cierre Comercial"
    },
    "final_conversion": {
        "name": "Conversión final de sesión a venta",
        "formula": "(ventas_atribuidas / sesiones_atribuidas) * 100",
        "numerator": "attributed_sales",
        "denominator": "attributed_sessions",
        "factor": 100.0,
        "unit": "%",
        "category": "Efectividad Global"
    },
    "drop_rate": {
        "name": "Tasa de pérdida entre etapas",
        "formula": "((etapa_anterior - etapa_siguiente) / etapa_anterior) * 100",
        "factor": 100.0,
        "unit": "%",
        "category": "Deserción / Abandono"
    },
    "cpa": {
        "name": "CPA (Costo por Adquisición)",
        "formula": "inversion / ventas_atribuidas",
        "numerator": "cost",
        "denominator": "attributed_sales",
        "factor": 1.0,
        "unit": "$",
        "category": "Rentabilidad"
    },
    "roas": {
        "name": "ROAS (Retorno de Inversión Publicitaria)",
        "formula": "ingresos_atribuidos / inversion",
        "numerator": "attributed_revenue",
        "denominator": "cost",
        "factor": 1.0,
        "unit": "x",
        "category": "Rentabilidad"
    }
}

# Línea base inmutable de 30 días para los 5 embudos (4 canales + Total)
GROUND_TRUTH_DATA = {
    "Facebook": {
        "impressions": 30000, "clicks": 1200, "attributed_sessions": 1080,
        "whatsapp_button_clicks": 216, "attributed_conversations": 90,
        "qualified_leads": 45, "attributed_sales": 12, "cost": 150.0, "attributed_revenue": 300.0
    },
    "Instagram": {
        "impressions": 25000, "clicks": 1500, "attributed_sessions": 1350,
        "whatsapp_button_clicks": 324, "attributed_conversations": 135,
        "qualified_leads": 65, "attributed_sales": 18, "cost": 180.0, "attributed_revenue": 450.0
    },
    "TikTok": {
        "impressions": 35000, "clicks": 1800, "attributed_sessions": 1620,
        "whatsapp_button_clicks": 243, "attributed_conversations": 72,
        "qualified_leads": 30, "attributed_sales": 6, "cost": 120.0, "attributed_revenue": 150.0
    },
    "Google Ads": {
        "impressions": 10000, "clicks": 500, "attributed_sessions": 450,
        "whatsapp_button_clicks": 117, "attributed_conversations": 63,
        "qualified_leads": 40, "attributed_sales": 18, "cost": 150.0, "attributed_revenue": 450.0
    },
    "Total": {
        "impressions": 100000, "clicks": 5000, "attributed_sessions": 4500,
        "whatsapp_button_clicks": 900, "attributed_conversations": 360,
        "qualified_leads": 180, "attributed_sales": 54, "cost": 600.0, "attributed_revenue": 1350.0
    }
}


def safe_divide(num: float, den: float, default: float = 0.0) -> float:
    """Manejo seguro de división protegiendo contra cero y valores no numéricos."""
    try:
        if den is None or math.isnan(den) or den == 0.0:
            return default
        return num / den
    except (ZeroDivisionError, TypeError):
        return default


def calculate_ground_truth(metric_key: str, channel: str) -> Optional[float]:
    """Calcula el valor exacto de referencia para una métrica y canal dados."""
    if metric_key not in REFERENCE_METRICS:
        return None
    data = GROUND_TRUTH_DATA.get(channel, GROUND_TRUTH_DATA["Total"])
    ref = REFERENCE_METRICS[metric_key]

    if metric_key == "drop_rate":
        return None

    num_var = ref.get("numerator")
    den_var = ref.get("denominator")
    num_val = float(data.get(num_var, 0))
    den_val = float(data.get(den_var, 0))

    if den_val == 0:
        return 0.0

    raw_val = (num_val / den_val) * ref["factor"]
    return round(raw_val, 4)


def get_full_metrics_matrix() -> Dict[str, Dict[str, float]]:
    """Genera la matriz completa de indicadores para todos los canales y métricas."""
    matrix = {}
    for ch in ["Facebook", "Instagram", "TikTok", "Google Ads", "Total"]:
        matrix[ch] = {}
        for m_key in REFERENCE_METRICS.keys():
            if m_key != "drop_rate":
                matrix[ch][m_key] = calculate_ground_truth(m_key, ch)
    return matrix


def validate_student_calculation(submission: Dict[str, Any]) -> Dict[str, Any]:
    """
    Evalúa matemáticamente un cálculo registrado por el estudiante:
    - Verifica compatibilidad de variables numerador/denominador.
    - Comprueba factor de multiplicación y unidad.
    - Aplica tolerancia de redondeo (±0.05 absoluto o ±2% relativo).
    - Protege divisiones por cero.
    """
    metric_key = submission.get("metric_key", "")
    channel = submission.get("channel", "Total")
    num_var = submission.get("num_var", "")
    den_var = submission.get("den_var", "")
    factor = float(submission.get("factor", 1.0))
    student_val = float(submission.get("student_value", 0.0))

    if metric_key not in REFERENCE_METRICS:
        return {
            "valid": False,
            "score": 0.0,
            "feedback": "Métrica no catalogada en la taxonomía oficial del simulador."
        }

    ref = REFERENCE_METRICS[metric_key]
    num_ok = (num_var == ref.get("numerator"))
    den_ok = (den_var == ref.get("denominator"))
    factor_ok = abs(factor - ref.get("factor", 1.0)) < 0.01

    true_val = calculate_ground_truth(metric_key, channel)
    if true_val is None:
        return {"valid": False, "score": 0.0, "feedback": "No se puede calcular valor de verdad para esta combinación."}

    val_diff = abs(student_val - true_val)
    val_ok = (val_diff <= 0.05) or (true_val > 0 and (val_diff / true_val) <= 0.02)

    score = 0.0
    if num_ok: score += 0.25
    if den_ok: score += 0.25
    if factor_ok: score += 0.20
    if val_ok: score += 0.30

    is_valid = (score >= 0.90)

    return {
        "valid": is_valid,
        "score": round(score, 2),
        "num_ok": num_ok,
        "den_ok": den_ok,
        "factor_ok": factor_ok,
        "value_ok": val_ok,
        "expected_value": true_val,
        "student_value": student_val,
        "channel": channel,
        "metric_name": ref["name"],
        "unit": ref["unit"]
    }


def validate_funnel_quantities(channel: str, stages: Dict[str, int]) -> Dict[str, Any]:
    """
    Verifica que las cantidades introducidas por el estudiante para un embudo específico
    correspondan con la línea base de los 30 días de la empresa.
    """
    expected = GROUND_TRUTH_DATA.get(channel, GROUND_TRUTH_DATA["Total"])

    keys_map = {
        "impressions": stages.get("impressions", 0),
        "clicks": stages.get("clicks", 0),
        "attributed_sessions": stages.get("sessions", 0),
        "whatsapp_button_clicks": stages.get("wa_clicks", 0),
        "attributed_conversations": stages.get("conversations", 0),
        "qualified_leads": stages.get("qualified", 0),
        "attributed_sales": stages.get("sales", 0)
    }

    correct_count = 0
    details = {}
    for k, st_val in keys_map.items():
        exp_val = expected.get(k, 0)
        match = (st_val == exp_val)
        if match:
            correct_count += 1
        details[k] = {"student": st_val, "expected": exp_val, "match": match}

    accuracy = correct_count / len(keys_map)
    return {
        "channel": channel,
        "correct_stages": correct_count,
        "total_stages": len(keys_map),
        "accuracy": round(accuracy, 2),
        "is_complete": (correct_count == len(keys_map)),
        "details": details
    }


def calculate_scenario_economics(
    baseline_sales: int = 54,
    baseline_revenue: float = 1350.0,
    projected_sales: int = 54,
    intervention_cost: float = 0.0,
    unit_price: float = 25.0,
    unit_variable_cost: float = 10.0,
    initial_ad_spend: float = 600.0
) -> Dict[str, Any]:
    """
    Calcula el impacto económico completo incluyendo contribución marginal incremental
    deduciendo los costos de intervención y costos variables de producto ($10/caja).
    """
    gross_revenue = projected_sales * unit_price
    cogs = projected_sales * unit_variable_cost
    gross_margin = gross_revenue - cogs

    delta_sales = projected_sales - baseline_sales
    delta_revenue = gross_revenue - baseline_revenue

    # Margen de contribución unitario = $25 - $10 = $15 por caja
    unit_contribution_margin = unit_price - unit_variable_cost
    incremental_gross_margin = delta_sales * unit_contribution_margin

    # Margen Incremental Neto después de deducir el costo de la intervención táctica
    net_incremental_contribution = incremental_gross_margin - intervention_cost

    total_spend = initial_ad_spend + intervention_cost
    projected_cpa = safe_divide(total_spend, projected_sales, 0.0)
    projected_roas = safe_divide(gross_revenue, total_spend, 0.0)

    roi_intervention = safe_divide(net_incremental_contribution, intervention_cost, 0.0) * 100.0 if intervention_cost > 0 else 0.0

    return {
        "projected_sales": projected_sales,
        "gross_revenue": round(gross_revenue, 2),
        "cogs": round(cogs, 2),
        "gross_margin": round(gross_margin, 2),
        "delta_sales": delta_sales,
        "delta_revenue": round(delta_revenue, 2),
        "intervention_cost": round(intervention_cost, 2),
        "total_investment": round(total_spend, 2),
        "net_incremental_contribution": round(net_incremental_contribution, 2),
        "projected_cpa": round(projected_cpa, 2),
        "projected_roas": round(projected_roas, 2),
        "roi_intervention_pct": round(roi_intervention, 1)
    }
