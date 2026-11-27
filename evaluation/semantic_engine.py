"""
Motor de Evaluación Semántica y Argumentativa Universitaria - CONVERSION LAB v2.0
Evalúa cualitativamente las respuestas exigiendo la presencia obligatoria de términos
de la Nube de Palabras Clave (Keywords Cloud), evidencia numérica verificable y ausencia de relleno.
"""

import re
import os
import json
from typing import Dict, Any, List, Optional, Set

KEYWORDS_CLOUD_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "keywords_cloud.json")

DEFAULT_CLUSTERS = {
    "etapa_1_hipotesis": {
        "title": "Nube Obligatoria: Planteamiento e Hipótesis (Etapa 1)",
        "min_required": 3,
        "keywords": [
            { "term": "embudo", "synonyms": ["embudo", "funnel", "recorrido"] },
            { "term": "conversión", "synonyms": ["conversión", "conversion", "tasa de conversión"] },
            { "term": "adquisición", "synonyms": ["adquisición", "adquisicion", "tráfico", "canales", "clics"] },
            { "term": "atribución", "synonyms": ["atribución", "atribucion", "trazabilidad", "origen"] },
            { "term": "pérdida", "synonyms": ["pérdida", "perdida", "fuga", "abandono", "deserción", "caída"] },
            { "term": "plataformas", "synonyms": ["facebook", "instagram", "tiktok", "google ads", "google", "canales"] },
            { "term": "whatsapp", "synonyms": ["whatsapp", "chat", "cierre comercial", "conversaciones"] },
            { "term": "rentabilidad", "synonyms": ["rentabilidad", "eficiencia", "costo", "retorno", "cpa", "roas"] }
        ]
    },
    "etapa_2_depuracion": {
        "title": "Nube Obligatoria: Auditoría y Calidad de Datos (Etapa 2)",
        "min_required": 3,
        "keywords": [
            { "term": "utm", "synonyms": ["utm", "parámetros utm", "etiquetas utm", "código utm"] },
            { "term": "nomenclatura", "synonyms": ["nomenclatura", "estandarización", "normalizar", "dispersa"] },
            { "term": "duplicados", "synonyms": ["duplicados", "duplicidad", "desduplicar", "doble clic"] },
            { "term": "ga4", "synonyms": ["ga4", "google analytics", "analítica web", "eventos"] },
            { "term": "sesiones", "synonyms": ["sesiones", "visitas", "sesión", "sesiones con interacción"] },
            { "term": "clics vs sesiones", "synonyms": ["clics vs sesiones", "latencia", "ad blocker", "discrepancia"] },
            { "term": "código de contacto", "synonyms": ["código de contacto", "journey_id", "sin código", "no atribuido"] },
            { "term": "ventana temporal", "synonyms": ["ventana temporal", "período", "30 días", "noviembre", "fuera de período"] }
        ]
    },
    "etapa_4_metricas": {
        "title": "Nube Obligatoria: Interpretación de Métricas (Etapa 4)",
        "min_required": 3,
        "keywords": [
            { "term": "ctr", "synonyms": ["ctr", "tasa de clics", "click-through"] },
            { "term": "cpc", "synonyms": ["cpc", "costo por clic", "coste por clic"] },
            { "term": "cpa", "synonyms": ["cpa", "costo por adquisición", "costo por venta"] },
            { "term": "roas", "synonyms": ["roas", "retorno publicitario", "retorno de inversión"] },
            { "term": "tasa de cierre", "synonyms": ["tasa de cierre", "cierre de ventas", "efectividad"] },
            { "term": "comparación", "synonyms": ["en comparación con", "frente a", "a diferencia de", "mientras que", "superior a"] },
            { "term": "volumen vs rentabilidad", "synonyms": ["volumen", "rentabilidad", "eficiencia", "tráfico"] },
            { "term": "inversión", "synonyms": ["inversión", "inversion", "presupuesto", "gasto publicitario"] }
        ]
    },
    "etapa_5_diagnostico": {
        "title": "Nube Obligatoria: Diagnóstico y Decisiones de Presupuesto (Etapa 5)",
        "min_required": 3,
        "keywords": [
            { "term": "cuello de botella", "synonyms": ["cuello de botella", "punto crítico", "fuga principal", "mayor pérdida"] },
            { "term": "tiempo de respuesta", "synonyms": ["tiempo de respuesta", "demora", "minutos", "espera"] },
            { "term": "rebote móvil", "synonyms": ["rebote móvil", "rebote", "bounce rate", "dispositivo móvil", "smartphones", "móvil"] },
            { "term": "landing page", "synonyms": ["landing page", "landing", "página de destino", "tiempo de carga", "velocidad"] },
            { "term": "llamada a la acción", "synonyms": ["llamada a la acción", "cta", "botón whatsapp", "botón flotante"] },
            { "term": "presupuesto", "synonyms": ["presupuesto", "300", "$300", "asignación", "distribución", "inversión", "reasigna"] },
            { "term": "evidencia numérica", "synonyms": ["ventas", "%", "$", "minutos", "segundos", "cpa", "roas"] },
            { "term": "etapa afectada", "synonyms": ["etapa", "adquisición", "activación", "cierre", "calificación"] }
        ]
    },
    "etapa_6_recomendacion": {
        "title": "Nube Obligatoria: Simulación y Dictamen Ejecutivo (Etapa 6)",
        "min_required": 3,
        "keywords": [
            { "term": "margen de contribución", "synonyms": ["margen de contribución", "margen unitario", "$15", "costo variable"] },
            { "term": "contribución incremental", "synonyms": ["contribución incremental", "margen incremental neto", "ganancia neta"] },
            { "term": "escenarios", "synonyms": ["escenario", "conservador", "esperado", "optimista"] },
            { "term": "supuestos", "synonyms": ["supuestos", "hipótesis", "estimación", "modelo matemático"] },
            { "term": "riesgos y limitaciones", "synonyms": ["riesgos", "limitaciones", "incertidumbre", "capacidad operativa"] },
            { "term": "recomendación gerencial", "synonyms": ["recomendación", "estrategia", "prioridad", "plan de acción"] },
            { "term": "roas proyectado", "synonyms": ["roas proyectado", "cpa proyectado", "retorno esperado"] }
        ]
    }
}

COMPARATIVE_PATTERNS = [
    r"\ba diferencia de\b", r"\ben comparación con\b", r"\bfrente a\b",
    r"\bmientras que\b", r"\bmayor que\b", r"\bmenor que\b",
    r"\bsuperior a\b", r"\binferior a\b", r"\bpor el contrario\b",
    r"\bsin embargo\b", r"\bmás eficiente que\b", r"\bmenos rentable que\b",
    r"\bduplica\b", r"\btriplica\b", r"\bcontrasta\b"
]

REPETITIVE_FILLER_PATTERNS = [
    r"(\b\w+\b)(?:\s+\1){2,}",
    r"^(?:asdf|bueno|bien|ok|prueba|hola|test|nada|ninguno|todo bien|sii|noo)\b",
    r"^(?:hay que optimizar|es importante optimizar|debemos mejorar|toca optimizar|se debe optimizar).*",
    r"^[\w\s]{1,40}$"
]

VERIFIABLE_SCENARIO_NUMBERS: Set[str] = {
    "4500", "4.500", "5000", "5.000", "100000", "100.00", "100.000",
    "900", "360", "180", "54", "25", "25.00", "600", "300",
    "150", "180", "120", "12", "18", "6", "1.350", "1350",
    "4%", "6%", "5.14%", "5%", "20%", "24%", "15%", "26%",
    "40%", "50%", "30%", "1.2%", "1.20%", "2.0x", "2.5x", "1.25x", "3.0x",
    "3.8", "3.8s", "2.1", "2.1s", "2.9", "2.9s", "71.4%", "44.1%", "58.7%",
    "5", "15", "30"
}


def detect_filler_or_gibberish(text: str) -> bool:
    """Detecta si el texto es basura, repetición vacía o carece de longitud mínima."""
    stripped = text.strip()
    if len(stripped) < 45:
        return True

    words = stripped.split()
    if len(words) < 10:
        return True

    unique_words = set(w.lower() for w in words)
    if len(unique_words) / len(words) < 0.50:
        return True

    for pat in REPETITIVE_FILLER_PATTERNS:
        if re.search(pat, stripped, re.IGNORECASE):
            return True

    return False


def extract_numerical_evidence(text: str) -> List[str]:
    """Extrae números, monedas, porcentajes o unidades métricas del texto."""
    matches = re.findall(r'\b\$?\d+(?:[\.,]\d+)?\s*(?:%|\$|x|min|seg|s|usd|k)?\b', text, re.IGNORECASE)
    return matches


def evaluate_against_cloud(text: str, cluster_key: str = "auto") -> Dict[str, Any]:
    """Verifica qué términos de la nube de palabras clave obligatoria están presentes en el texto."""
    clusters = DEFAULT_CLUSTERS
    if os.path.exists(KEYWORDS_CLOUD_FILE):
        try:
            with open(KEYWORDS_CLOUD_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                clusters = data.get("clusters", DEFAULT_CLUSTERS)
        except Exception:
            clusters = DEFAULT_CLUSTERS

    # Si cluster_key es "auto" o None, buscar el cluster con mejor coincidencia
    lower = text.lower()
    candidate_keys = [cluster_key] if cluster_key in clusters else list(clusters.keys())

    best_res = None
    for ck in candidate_keys:
        cluster = clusters[ck]
        min_req = cluster.get("min_required", 3)
        keywords = cluster.get("keywords", [])

        matched = []
        missing = []
        for kw in keywords:
            term = kw.get("term", "")
            synonyms = kw.get("synonyms", [term])
            found = any(s.lower() in lower for s in synonyms)
            if found:
                matched.append(term)
            else:
                missing.append(term)

        is_compliant = (len(matched) >= min_req)
        ratio = min(1.0, len(matched) / max(1, min_req))

        res = {
            "cluster_key": ck,
            "cluster_title": cluster.get("title", ""),
            "min_required": min_req,
            "matched_count": len(matched),
            "matched_keywords": matched,
            "missing_keywords": missing,
            "is_compliant": is_compliant,
            "compliance_ratio": round(ratio, 2)
        }

        if best_res is None or (res["matched_count"] > best_res["matched_count"]):
            best_res = res

    return best_res or {
        "cluster_key": "general",
        "cluster_title": "General",
        "min_required": 3,
        "matched_count": 0,
        "matched_keywords": [],
        "missing_keywords": [],
        "is_compliant": False,
        "compliance_ratio": 0.0
    }


def evaluate_argument(
    text: str,
    context: Optional[str] = None,
    min_numbers_required: int = 2,
    cluster_key: str = "auto"
) -> Dict[str, Any]:
    """
    Evalúa integralmente una respuesta argumentativa exigiendo la presencia
    obligatoria de términos de la Nube de Palabras Clave:
    1. Pertinencia conceptual y Nube Obligatoria (30%)
    2. Evidencia numérica verificable (30%)
    3. Razonamiento comparativo (20%)
    4. Coherencia resolutiva y de acción (20%)
    """
    if detect_filler_or_gibberish(text):
        return {
            "score": 0.0,
            "score_percent": 0.0,
            "grade_10": 0.0,
            "status": "Insuficiente",
            "is_filler": True,
            "cloud_compliance": {
                "matched_count": 0,
                "is_compliant": False,
                "matched_keywords": [],
                "missing_keywords": []
            },
            "criteria_scores": {
                "cloud_keywords": 0.0,
                "numeric_evidence": 0.0,
                "comparative_reasoning": 0.0,
                "action_coherence": 0.0
            },
            "feedback": "Respuesta no evaluable: contenido demasiado breve, genérico o sin fundamentación analítica.",
            "requires_teacher_review": False
        }

    lower_text = text.lower()

    # 1. Verificación obligatoria de la Nube de Palabras Clave (30%)
    cloud_res = evaluate_against_cloud(text, cluster_key)
    if cloud_res["is_compliant"]:
        cloud_score = 0.30
    else:
        cloud_score = round(cloud_res["compliance_ratio"] * 0.15, 3)

    # 2. Evidencia Numérica Verificable (30%)
    detected_numbers = extract_numerical_evidence(text)
    verified_scenario_numbers = [num for num in detected_numbers if any(sn in num for sn in VERIFIABLE_SCENARIO_NUMBERS)]

    if len(verified_scenario_numbers) >= min_numbers_required:
        numeric_score = 0.30
    elif len(detected_numbers) >= min_numbers_required:
        numeric_score = 0.20
    elif len(detected_numbers) >= 1:
        numeric_score = 0.10
    else:
        numeric_score = 0.0

    # 3. Razonamiento Comparativo (20%)
    has_comparison = any(re.search(pat, lower_text) for pat in COMPARATIVE_PATTERNS)
    mentions_multiple_channels = sum(1 for ch in ["facebook", "instagram", "tiktok", "google"] if ch in lower_text) >= 2
    if has_comparison and mentions_multiple_channels:
        comparative_score = 0.20
    elif has_comparison or mentions_multiple_channels:
        comparative_score = 0.12
    else:
        comparative_score = 0.0

    # 4. Coherencia Resolutiva y Acciones (20%)
    has_action_terms = any(term in lower_text for term in ["optimizar", "rediseñar", "reasignar", "presupuesto", "velocidad", "cta", "seguimiento", "crm", "prueba a/b", "reasigna"])
    word_count = len(text.split())
    if has_action_terms and word_count >= 25:
        coherence_score = 0.20
    elif has_action_terms or word_count >= 15:
        coherence_score = 0.10
    else:
        coherence_score = 0.04

    raw_total = cloud_score + numeric_score + comparative_score + coherence_score
    if not cloud_res["is_compliant"]:
        raw_total = min(0.45, raw_total)

    total_score = round(min(1.0, raw_total), 3)
    grade_10 = round(total_score * 10.0, 2)

    if total_score >= 0.75:
        status = "Excelente"
        feedback = f"Argumentación rigurosa: cumple con la Nube de Palabras Clave ({cloud_res['matched_count']} términos detectados: {', '.join(cloud_res['matched_keywords'])}), evidencia numérica y razonamiento comparativo."
        requires_review = False
    elif total_score >= 0.50:
        status = "Aceptable"
        feedback = f"Argumentación en desarrollo: incluye {cloud_res['matched_count']} términos de la nube obligatoria. Se recomienda incorporar: {', '.join(cloud_res['missing_keywords'][:3])}."
        requires_review = False
    else:
        status = "Pendiente / Insuficiente"
        feedback = f"Faltan términos obligatorios de la Nube de Palabras Clave (mínimo requerido: {cloud_res['min_required']}). Términos sugeridos: {', '.join(cloud_res['missing_keywords'][:4])}."
        requires_review = True

    return {
        "score": total_score,
        "score_percent": round(total_score * 100.0, 1),
        "grade_10": grade_10,
        "status": status,
        "is_filler": False,
        "cloud_compliance": cloud_res,
        "criteria_scores": {
            "cloud_keywords": round(cloud_score, 3),
            "numeric_evidence": round(numeric_score, 3),
            "comparative_reasoning": round(comparative_score, 3),
            "action_coherence": round(coherence_score, 3)
        },
        "numbers_detected_count": len(detected_numbers),
        "verified_scenario_numbers": verified_scenario_numbers,
        "feedback": feedback,
        "requires_teacher_review": requires_review
    }
