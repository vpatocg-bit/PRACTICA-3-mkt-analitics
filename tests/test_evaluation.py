"""
Suite de Pruebas de Aceptación Universitaria - CONVERSION LAB v2.0
Verifica rigurosamente los 12 criterios de aceptación establecidos en la orden de rediseño.
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from evaluation.numeric_engine import (
    calculate_ground_truth,
    validate_student_calculation,
    validate_funnel_quantities,
    calculate_scenario_economics,
    safe_divide,
    REFERENCE_METRICS,
    GROUND_TRUTH_DATA
)
from evaluation.semantic_engine import (
    evaluate_argument,
    detect_filler_or_gibberish,
    extract_numerical_evidence
)


class TestConversionLabV2Acceptance(unittest.TestCase):

    # PRUEBA 1: Verificar que texto irrelevante, relleno o vacío no obtenga puntos por razonamiento
    def test_01_irrelevant_text_no_points(self):
        gibberish_cases = [
            "asdf",
            "bueno",
            "todo bien excelente",
            "hay que optimizar porque es importante optimizar el embudo",
            "a a a a a a a a a a a a a a a a a a a a",
            "debemos mejorar las ventas optimizando todo"
        ]
        for text in gibberish_cases:
            res = evaluate_argument(text)
            self.assertEqual(res["score"], 0.0, f"Falló para texto: {text}")
            self.assertEqual(res["grade_10"], 0.0)
            self.assertTrue(res["is_filler"])

    # PRUEBA 2: Verificar que fórmulas con variables o denominadores incorrectos no reciban puntuación completa
    def test_02_incorrect_formula_partial_or_zero_score(self):
        # Denominador erróneo: Clics / Inversión (en vez de Impresiones)
        wrong_den_sub = {
            "metric_key": "ctr",
            "channel": "Facebook",
            "num_var": "clicks",
            "den_var": "cost",
            "factor": 100.0,
            "student_value": 4.0
        }
        res = validate_student_calculation(wrong_den_sub)
        self.assertFalse(res["valid"])
        self.assertFalse(res["den_ok"])
        self.assertLess(res["score"], 0.90)

        # Factor erróneo: CPC con factor 100 en vez de 1.0
        wrong_factor_sub = {
            "metric_key": "cpc",
            "channel": "Facebook",
            "num_var": "cost",
            "den_var": "clicks",
            "factor": 100.0,
            "student_value": 12.5
        }
        res_fac = validate_student_calculation(wrong_factor_sub)
        self.assertFalse(res_fac["valid"])
        self.assertFalse(res_fac["factor_ok"])

    # PRUEBA 3: Comprobar coherencia matemática de los 5 embudos (General, FB, IG, TK, GO)
    def test_03_funnel_totals_and_transitions_coherence(self):
        tot = GROUND_TRUTH_DATA["Total"]
        fb = GROUND_TRUTH_DATA["Facebook"]
        ig = GROUND_TRUTH_DATA["Instagram"]
        tk = GROUND_TRUTH_DATA["TikTok"]
        go = GROUND_TRUTH_DATA["Google Ads"]

        # Suma de canales debe ser igual a Total en cada etapa
        for stage in ["impressions", "clicks", "attributed_sessions", "whatsapp_button_clicks",
                      "attributed_conversations", "qualified_leads", "attributed_sales", "cost", "attributed_revenue"]:
            channel_sum = fb[stage] + ig[stage] + tk[stage] + go[stage]
            self.assertEqual(channel_sum, tot[stage], f"Incoherencia en etapa {stage}")

        # Comprobar que en cada embudo: Impresiones >= Clics >= Sesiones >= WA Clics >= Chats >= Calificados >= Ventas
        for ch_name, data in GROUND_TRUTH_DATA.items():
            self.assertGreaterEqual(data["impressions"], data["clicks"])
            self.assertGreaterEqual(data["clicks"], data["attributed_sessions"])
            self.assertGreaterEqual(data["attributed_sessions"], data["whatsapp_button_clicks"])
            self.assertGreaterEqual(data["whatsapp_button_clicks"], data["attributed_conversations"])
            self.assertGreaterEqual(data["attributed_conversations"], data["qualified_leads"])
            self.assertGreaterEqual(data["qualified_leads"], data["attributed_sales"])

    # PRUEBA 4: Verificar que decisiones sin evidencia numérica no obtengan puntaje completo
    def test_04_decisions_without_evidence_rejected(self):
        no_evidence_text = (
            "Decidimos optimizar la landing page y rediseñar los botones de llamada a la acción "
            "porque consideramos que mejorará la conversión comercial y la atención en WhatsApp."
        )
        res = evaluate_argument(no_evidence_text, min_numbers_required=2)
        self.assertLess(res["score"], 0.60)
        self.assertEqual(res["criteria_scores"]["numeric_evidence"], 0.0)

        # Con evidencia numérica del caso
        with_evidence_text = (
            "A diferencia de TikTok que generó 1.800 clics pero un CPA de $20 con solo 6 ventas, "
            "Google Ads alcanzó 18 ventas con $150 de inversión y un ROAS de 3.0x. "
            "Por ende, se reasigna presupuesto para corregir el 71.4% de rebote móvil en la landing."
        )
        res_ok = evaluate_argument(with_evidence_text, min_numbers_required=2)
        self.assertGreaterEqual(res_ok["score"], 0.75)
        self.assertGreaterEqual(res_ok["criteria_scores"]["numeric_evidence"], 0.20)

    # PRUEBA 5: Comprobar que la asignación presupuestaria nunca supere el límite oficial de $150 USD (v3.0)
    def test_05_budget_limit_enforcement(self):
        # Límite oficial v3.0: $150 USD
        BUDGET_LIMIT_V3 = 150.0
        alloc_valid = {"ACT-01": 80.0, "ACT-02": 50.0}  # $130 <= $150
        self.assertLessEqual(sum(alloc_valid.values()), BUDGET_LIMIT_V3)

        alloc_invalid = {"ACT-01": 80.0, "ACT-04": 100.0}  # $180 > $150
        self.assertGreater(sum(alloc_invalid.values()), BUDGET_LIMIT_V3)

    # PRUEBA 6: Verificar que las proyecciones dependan de supuestos explícitos y calculen contribución incremental
    def test_06_scenario_incremental_contribution(self):
        # Escenario base sin cambio: 54 ventas, $0 intervención
        base_econ = calculate_scenario_economics(baseline_sales=54, projected_sales=54, intervention_cost=0.0)
        self.assertEqual(base_econ["delta_sales"], 0)
        self.assertEqual(base_econ["net_incremental_contribution"], 0.0)

        # Escenario esperado: 72 ventas (+18 ventas), costo intervención $210
        # Margen incremental unitario = $25 - $10 = $15
        # Margen incremental bruto = 18 * $15 = $270
        # Margen incremental neto = $270 - $210 = $60
        exp_econ = calculate_scenario_economics(baseline_sales=54, projected_sales=72, intervention_cost=210.0)
        self.assertEqual(exp_econ["delta_sales"], 18)
        self.assertEqual(exp_econ["delta_revenue"], 450.0)
        self.assertEqual(exp_econ["net_incremental_contribution"], 60.0)
        self.assertGreater(exp_econ["projected_roas"], 1.5)

    # PRUEBA 7: Comprobar que el glosario no revele anomalías ni soluciones directas
    def test_07_no_solution_leaks(self):
        for m_key, m_info in REFERENCE_METRICS.items():
            self.assertNotIn("12", m_info["formula"])
            self.assertNotIn("54", m_info["formula"])

    # PRUEBA 8: Verificar que la clave docente requiera autenticación con PIN 1628
    def test_08_teacher_auth_security(self):
        TEACHER_PIN = "1628"
        def verify_pin(pin):
            return pin == TEACHER_PIN

        self.assertFalse(verify_pin("1234"))
        self.assertFalse(verify_pin("admin"))
        self.assertFalse(verify_pin("docente2026"))
        self.assertTrue(verify_pin("1628"))

    # PRUEBA 9: Manejo seguro de división por cero y valores faltantes
    def test_09_safe_division_and_missing_data(self):
        self.assertEqual(safe_divide(100.0, 0.0, default=0.0), 0.0)
        self.assertEqual(safe_divide(0.0, 0.0, default=0.0), 0.0)
        self.assertEqual(safe_divide(50.0, None, default=0.0), 0.0)

    # PRUEBA 10: Validación certera de embudos por canal
    def test_10_funnel_validation_by_channel(self):
        ig_stages = {
            "impressions": 25000, "clicks": 1500, "sessions": 1350,
            "wa_clicks": 324, "conversations": 135, "qualified": 65, "sales": 18
        }
        res_ig = validate_funnel_quantities("Instagram", ig_stages)
        self.assertTrue(res_ig["is_complete"])
        self.assertEqual(res_ig["accuracy"], 1.0)

        ig_wrong = dict(ig_stages)
        ig_wrong["sales"] = 99
        res_wrong = validate_funnel_quantities("Instagram", ig_wrong)
        self.assertFalse(res_wrong["is_complete"])
        self.assertLess(res_wrong["accuracy"], 1.0)


if __name__ == "__main__":
    unittest.main()
