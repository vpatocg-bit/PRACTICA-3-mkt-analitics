import json
import random
from datetime import datetime, timedelta

random.seed(42)

base_path = 'C:/Users/HOME/Desktop/PRACTICAS 8CTAVO SEMESTRE/PRACTICA 3 CONVERSION LAB/data'

# 1. Objectives
objectives = [
    {
        "id": "OBJ-01",
        "title": "Aumentar visitas a la landing page",
        "stage": "Adquisición",
        "problem": "Rendimiento y costo de adquisición desde canales pagados y orgánicos.",
        "hypothesis_prompt": "¿Por qué la pérdida entre impresiones y clics/sesiones varía drásticamente entre Google Ads y TikTok?",
        "focus_metrics": ["CTR", "CPC", "CPM", "Tasa de llegada a landing"]
    },
    {
        "id": "OBJ-02",
        "title": "Incrementar clics hacia WhatsApp en las landing pages",
        "stage": "Activación / Interacción",
        "problem": "Efectividad de la página de destino y experiencia móvil.",
        "hypothesis_prompt": "¿Qué landing page y dispositivo presentan la mayor fuga de visitantes antes de iniciar contacto?",
        "focus_metrics": ["Tasa de clic a WhatsApp", "Tasa de rebote", "Tiempo de interacción por dispositivo"]
    },
    {
        "id": "OBJ-03",
        "title": "Generar más conversaciones efectivas en WhatsApp",
        "stage": "Contacto y Transición",
        "problem": "Fuga entre el clic registrado en la web y la conversación real en WhatsApp Business.",
        "hypothesis_prompt": "¿Por qué existen 900 clics en botón de WhatsApp pero solo 360 conversaciones registradas en el chat?",
        "focus_metrics": ["Tasa de conversación", "Pérdida Clic-Conversación", "Atribución de contacto"]
    },
    {
        "id": "OBJ-04",
        "title": "Aumentar la calificación de oportunidades comerciales",
        "stage": "Calificación",
        "problem": "Calidad del lead y pertinencia de la consulta según canal de origen.",
        "hypothesis_prompt": "¿Qué canales atraen prospectos con verdadera intención de compra frente a curiosos que abandonan?",
        "focus_metrics": ["Tasa de calificación", "Motivos de descarte", "Volumen de prospectos calificados"]
    },
    {
        "id": "OBJ-05",
        "title": "Incrementar las ventas y tasa de cierre comercial",
        "stage": "Cierre y Conversión Final",
        "problem": "Efectividad del proceso de atención en WhatsApp y tiempos de respuesta.",
        "hypothesis_prompt": "¿Cuál es el impacto del tiempo de respuesta del vendedor sobre la probabilidad de concretar la venta?",
        "focus_metrics": ["Tasa de cierre", "Conversión final", "Tiempo de primera respuesta"]
    },
    {
        "id": "OBJ-06",
        "title": "Reducir el costo por adquisición (CPA) y maximizar el ROAS",
        "stage": "Eficiencia Financiera",
        "problem": "Eficiencia de la inversión publicitaria y asignación óptima de presupuesto.",
        "hypothesis_prompt": "¿Qué campaña genera el menor costo por cliente adquirido y mayor retorno sobre la inversión?",
        "focus_metrics": ["CPA", "ROAS", "Rentabilidad atribuida"]
    }
]

with open(f'{base_path}/objectives.json', 'w', encoding='utf-8') as f:
    json.dump(objectives, f, indent=2, ensure_ascii=False)

# 2. Glossary
glossary = {
    "conversion": {
        "term": "Conversión",
        "description": "Acción objetivo o resultado esperado completado por el usuario en el embudo (clic, contacto, reserva o venta).",
        "synonyms": ["accion objetivo", "meta completada", "resultado esperado", "cierre", "exito comercial"]
    },
    "abandonment": {
        "term": "Abandono / Deserción",
        "description": "Pérdida o salida de usuarios entre una etapa y la subsiguiente del recorrido digital.",
        "synonyms": ["perdida", "desercion", "fuga", "drop-off", "caida", "salida"]
    },
    "ctr": {
        "term": "CTR (Click-Through Rate)",
        "description": "Porcentaje de personas que hicieron clic en el enlace tras visualizar un anuncio o publicación.",
        "synonyms": ["tasa de clics", "ratio de clics", "porcentaje de clics", "click-through"]
    },
    "cpc": {
        "term": "CPC (Cost per Click)",
        "description": "Costo promedio pagado por cada clic obtenido en una campaña publicitaria.",
        "synonyms": ["costo por clic", "coste por clic", "precio por clic"]
    },
    "cpm": {
        "term": "CPM (Cost per Mille)",
        "description": "Costo por cada mil impresiones generadas por un anuncio.",
        "synonyms": ["costo por mil impresiones", "coste por mil"]
    },
    "cpa": {
        "term": "CPA (Cost per Acquisition)",
        "description": "Inversión publicitaria requerida para concretar una venta o adquisición de cliente atribuida.",
        "synonyms": ["costo por adquisicion", "coste por cliente", "costo por venta", "cac"]
    },
    "roas": {
        "term": "ROAS (Return on Ad Spend)",
        "description": "Retorno de la inversión publicitaria calculado como ingresos atribuidos sobre presupuesto invertido.",
        "synonyms": ["retorno de la inversion publicitaria", "retorno publicitario", "ingresos sobre gasto"]
    },
    "landing_page": {
        "term": "Landing Page",
        "description": "Página web de destino diseñada específicamente para recibir tráfico y canalizar la conversión.",
        "synonyms": ["pagina de destino", "pagina de aterrizaje", "pagina web"]
    },
    "attribution": {
        "term": "Atribución Digital",
        "description": "Asignación fundamentada del crédito comercial de una conversión a los canales y campañas precedentes.",
        "synonyms": ["atribucion", "asignacion de origen", "traqueo", "trazabilidad", "origen del lead"]
    },
    "bottleneck": {
        "term": "Cuello de Botella",
        "description": "Punto de fricción o restricción donde se concentra la mayor pérdida o retraso del flujo de usuarios.",
        "synonyms": ["punto critico", "restriccion de flujo", "fuga principal", "friccion", "barrera"]
    },
    "lead": {
        "term": "Lead / Oportunidad Comercial",
        "description": "Contacto individual que ha mostrado interés específico en comprar y cuenta con datos para seguimiento.",
        "synonyms": ["prospecto", "oportunidad", "contacto calificado", "cliente potencial"]
    },
    "utm": {
        "term": "Parámetros UTM",
        "description": "Etiquetas de seguimiento anexadas a la URL para identificar fuente, medio y campaña en analítica.",
        "synonyms": ["codigos utm", "etiquetas utm", "parametros de campana", "utm source", "utm campaign"]
    },
    "cta": {
        "term": "CTA (Call to Action)",
        "description": "Botón o llamado a la acción diseñado para guiar al usuario hacia el siguiente paso del embudo.",
        "synonyms": ["llamada a la accion", "boton de accion", "boton whatsapp"]
    }
}

with open(f'{base_path}/glossary.json', 'w', encoding='utf-8') as f:
    json.dump(glossary, f, indent=2, ensure_ascii=False)

# 3. Landing Pages
landing_pages = [
    {
        "id": "LP-A",
        "name": "Catálogo General de Productos",
        "url_path": "/catalogo",
        "description": "Muestra la variedad completa de conservas, dulces de higo y mermeladas con precios individuales y fotos de producto.",
        "load_time_seconds": 3.8,
        "mobile_score": 62,
        "desktop_score": 88,
        "traffic_share": "40% de sesiones (1.800 sesiones)",
        "whatsapp_clicks": 280,
        "click_rate": "15.55%",
        "bounce_rate_mobile": "71.4%",
        "bounce_rate_desktop": "46.2%",
        "avg_time_on_page": "42 segundos",
        "ux_issues": [
            "Demasiados productos en la cabecera confunden al usuario móvil.",
            "Botón de WhatsApp debajo del pliegue (requiere 3 scrolls en móvil).",
            "Carga lenta de imágenes sin optimizar en formato PNG pesado."
        ]
    },
    {
        "id": "LP-B",
        "name": "Promoción Cajas de Regalo Andinas",
        "url_path": "/cajas-regalo",
        "description": "Página dedicada exclusivamente a cajas turísticas de $25 con empaque artesanal, ideal para regalos y turistas.",
        "load_time_seconds": 2.1,
        "mobile_score": 89,
        "desktop_score": 94,
        "traffic_share": "35.5% de sesiones (1.600 sesiones)",
        "whatsapp_clicks": 420,
        "click_rate": "26.25%",
        "bounce_rate_mobile": "44.1%",
        "bounce_rate_desktop": "35.0%",
        "avg_time_on_page": "1 minuto 18 segundos",
        "ux_issues": [
            "Excelente jerarquía visual y CTA flotante en versión móvil.",
            "Testimonios y sellos de calidad artesanal de Riobamba visibles.",
            "Falta selector rápido de cantidades antes de dar clic a WhatsApp."
        ]
    },
    {
        "id": "LP-C",
        "name": "Producto Tradicional Destacado (Higo con Queso)",
        "url_path": "/dulce-higo",
        "description": "Enfoque nostálgico e histórico de la receta riobambeña en paila de cobre, orientado al consumo personal y familiar.",
        "load_time_seconds": 2.9,
        "mobile_score": 74,
        "desktop_score": 90,
        "traffic_share": "24.5% de sesiones (1.100 sesiones)",
        "whatsapp_clicks": 200,
        "click_rate": "18.18%",
        "bounce_rate_mobile": "58.7%",
        "bounce_rate_desktop": "41.3%",
        "avg_time_on_page": "55 segundos",
        "ux_issues": [
            "Historia muy emotiva pero el precio no aparece de forma explícita.",
            "El botón hacia WhatsApp dice 'Conoce más' en lugar de 'Pide por WhatsApp'.",
            "No especifica los costos de envío interprovincial."
        ]
    }
]

with open(f'{base_path}/landing_pages.json', 'w', encoding='utf-8') as f:
    json.dump(landing_pages, f, indent=2, ensure_ascii=False)

# 4. Campaigns Summary & Daily Records
campaign_configs = [
    {
        "channel": "Facebook",
        "campaign_id": "CMP-FB-01",
        "campaign_name": "promo_local_fb",
        "type": "paid",
        "format": "Imagen y carrusel",
        "landing": "/catalogo",
        "utm_source": "facebook",
        "utm_medium": "cpc",
        "utm_campaign": "promo_local",
        "tot_impressions": 30000,
        "tot_clicks": 1200,
        "tot_sessions": 1080,
        "tot_wa_clicks": 216,
        "tot_conv": 90,
        "tot_qual": 45,
        "tot_sales": 12,
        "budget": 150.0,
        "revenue": 300.0
    },
    {
        "channel": "Instagram",
        "campaign_id": "CMP-IG-02",
        "campaign_name": "regalo_nov_ig",
        "type": "paid",
        "format": "Reels y carrusel",
        "landing": "/cajas-regalo",
        "utm_source": "instagram",
        "utm_medium": "paid_social",
        "utm_campaign": "regalo_nov",
        "tot_impressions": 25000,
        "tot_clicks": 1500,
        "tot_sessions": 1350,
        "tot_wa_clicks": 324,
        "tot_conv": 135,
        "tot_qual": 65,
        "tot_sales": 18,
        "budget": 180.0,
        "revenue": 450.0
    },
    {
        "channel": "TikTok",
        "campaign_id": "CMP-TK-03",
        "campaign_name": "viral_paila_tk",
        "type": "paid",
        "format": "Video vertical corto",
        "landing": "/dulce-higo",
        "utm_source": "tiktok",
        "utm_medium": "video_ad",
        "utm_campaign": "viral_paila",
        "tot_impressions": 35000,
        "tot_clicks": 1800,
        "tot_sessions": 1620,
        "tot_wa_clicks": 243,
        "tot_conv": 72,
        "tot_qual": 30,
        "tot_sales": 6,
        "budget": 120.0,
        "revenue": 150.0
    },
    {
        "channel": "Google Ads",
        "campaign_id": "CMP-GO-04",
        "campaign_name": "busqueda_dulces_google",
        "type": "paid",
        "format": "Anuncio de texto en búsqueda",
        "landing": "/cajas-regalo",
        "utm_source": "google",
        "utm_medium": "cpc",
        "utm_campaign": "busqueda_dulces",
        "tot_impressions": 10000,
        "tot_clicks": 500,
        "tot_sessions": 450,
        "tot_wa_clicks": 117,
        "tot_conv": 63,
        "tot_qual": 40,
        "tot_sales": 18,
        "budget": 150.0,
        "revenue": 450.0
    }
]

daily_campaign_records = []
start_date = datetime(2026, 11, 1)

for cfg in campaign_configs:
    days = 30
    weights = [random.uniform(0.7, 1.3) for _ in range(days)]
    sum_w = sum(weights)
    
    rem_imp = cfg["tot_impressions"]
    rem_clk = cfg["tot_clicks"]
    rem_ses = cfg["tot_sessions"]
    rem_wa  = cfg["tot_wa_clicks"]
    rem_cnv = cfg["tot_conv"]
    rem_ql  = cfg["tot_qual"]
    rem_sl  = cfg["tot_sales"]
    rem_sp  = cfg["budget"]
    rem_rv  = cfg["revenue"]

    for d in range(days):
        cur_date = (start_date + timedelta(days=d)).strftime("%Y-%m-%d")
        prop = weights[d] / sum_w
        if d == days - 1:
            d_imp = rem_imp
            d_clk = rem_clk
            d_ses = rem_ses
            d_wa  = rem_wa
            d_cnv = rem_cnv
            d_ql  = rem_ql
            d_sl  = rem_sl
            d_sp  = round(rem_sp, 2)
            d_rv  = round(rem_rv, 2)
        else:
            d_imp = int(round(cfg["tot_impressions"] * prop))
            d_clk = int(round(cfg["tot_clicks"] * prop))
            d_ses = int(round(cfg["tot_sessions"] * prop))
            d_wa  = int(round(cfg["tot_wa_clicks"] * prop))
            d_cnv = int(round(cfg["tot_conv"] * prop))
            d_ql  = int(round(cfg["tot_qual"] * prop))
            d_sl  = int(round(cfg["tot_sales"] * prop))
            d_sp  = round(cfg["budget"] * prop, 2)
            d_rv  = round(cfg["revenue"] * prop, 2)

            rem_imp -= d_imp
            rem_clk -= d_clk
            rem_ses -= d_ses
            rem_wa  -= d_wa
            rem_cnv -= d_cnv
            rem_ql  -= d_ql
            rem_sl  -= d_sl
            rem_sp  -= d_sp
            rem_rv  -= d_rv

        # Introducir deliberadamente en crudo 3 registros con nombres dispares para que el estudiante los audite
        raw_camp_name = cfg["campaign_name"]
        if cfg["channel"] == "Instagram" and d in [5, 12, 19]:
            raw_camp_name = "cajas_regalo_nov" if d == 5 else ("PROMO_REGALO" if d == 12 else "regalo_cajas")

        record = {
            "record_id": f"REC-{cfg['channel'][:2].upper()}-{d+1:02d}",
            "campaign_id": cfg["campaign_id"],
            "date": cur_date,
            "platform": cfg["channel"],
            "traffic_type": cfg["type"],
            "campaign_name": raw_camp_name,
            "format": cfg["format"],
            "impressions": d_imp,
            "clicks": d_clk,
            "reach": int(d_imp * random.uniform(0.75, 0.88)),
            "cost": d_sp,
            "attributed_sessions": d_ses,
            "whatsapp_button_clicks": d_wa,
            "attributed_conversations": d_cnv,
            "qualified_leads": d_ql,
            "attributed_sales": d_sl,
            "attributed_revenue": d_rv,
            "utm_source": cfg["utm_source"],
            "utm_medium": cfg["utm_medium"],
            "utm_campaign": raw_camp_name,
            "landing_page": cfg["landing"]
        }
        daily_campaign_records.append(record)

with open(f'{base_path}/campaigns.json', 'w', encoding='utf-8') as f:
    json.dump({
        "summary": campaign_configs,
        "daily_records": daily_campaign_records
    }, f, indent=2, ensure_ascii=False)

# 5. WhatsApp Chats (360) and Sales (54)
chat_segments = [
    {"range": "<= 5 min", "count": 80, "sales": 24, "min_time": 1, "max_time": 5},
    {"range": "6-15 min", "count": 100, "sales": 18, "min_time": 6, "max_time": 15},
    {"range": "16-30 min", "count": 90, "sales": 9, "min_time": 16, "max_time": 30},
    {"range": "> 30 min", "count": 90, "sales": 3, "min_time": 31, "max_time": 120}
]

channel_chat_targets = {
    "instagram": {"remaining_chats": 135, "remaining_sales": 18, "code": "IG", "camp": "regalo_nov"},
    "facebook": {"remaining_chats": 90, "remaining_sales": 12, "code": "FB", "camp": "promo_local"},
    "tiktok": {"remaining_chats": 72, "remaining_sales": 6, "code": "TK", "camp": "viral_paila"},
    "google": {"remaining_chats": 63, "remaining_sales": 18, "code": "GO", "camp": "busqueda_dulces"}
}

inquiry_types = ["Precio y catálogo", "Disponibilidad de cajas", "Costo de envío / despacho", "Ubicación en Riobamba", "Pedidos para eventos"]
loss_reasons = ["Demora excesiva en responder", "Costo de envío considerado alto", "Solo consultaba curiosidad", "No volvió a contestar tras envío de catálogo", "Preferencia por pago contra entrega no disponible"]

whatsapp_chats = []
conversions_list = []
chat_counter = 1

for seg in chat_segments:
    sales_needed = seg["sales"]
    chats_in_seg = seg["count"]
    sales_indices = set(random.sample(range(chats_in_seg), sales_needed))
    
    for i in range(chats_in_seg):
        is_sale = (i in sales_indices)
        is_qualified = is_sale or (random.random() < 0.45)
        
        valid_channels = []
        for ch_name, data in channel_chat_targets.items():
            if is_sale and data["remaining_sales"] > 0 and data["remaining_chats"] > 0:
                valid_channels.append(ch_name)
            elif not is_sale and data["remaining_chats"] > (data["remaining_sales"]):
                valid_channels.append(ch_name)
        if not valid_channels:
            valid_channels = list(channel_chat_targets.keys())
            
        chosen_ch = random.choice(valid_channels)
        channel_chat_targets[chosen_ch]["remaining_chats"] -= 1
        if is_sale:
            channel_chat_targets[chosen_ch]["remaining_sales"] -= 1
            
        ch_info = channel_chat_targets[chosen_ch]
        resp_min = random.randint(seg["min_time"], seg["max_time"])
        day_num = random.randint(1, 30)
        c_date = (start_date + timedelta(days=day_num-1)).strftime("%Y-%m-%d")
        c_time = f"{random.randint(8, 20):02d}:{random.randint(0, 59):02d}"
        
        conv_id = f"WA-2026-{chat_counter:04d}"
        journey_id = f"JRN-2026-{chat_counter:04d}"
        contact_code = f"C{chat_counter+100}"
        
        # Inconsistencia deliberada: 12 chats sin código
        has_code = True
        if chat_counter in [17, 43, 89, 112, 156, 188, 204, 233, 271, 299, 315, 340]:
            has_code = False
            contact_code = "SIN_CODIGO"
            
        chat_obj = {
            "conversation_id": conv_id,
            "journey_id": journey_id if has_code else "NO_VINCULADO",
            "contact_code": contact_code,
            "channel_source": chosen_ch,
            "campaign_code": ch_info["camp"] if has_code else "desconocido",
            "date": c_date,
            "time": c_time,
            "response_time_minutes": resp_min,
            "response_time_segment": seg["range"],
            "inquiry_type": random.choice(inquiry_types),
            "status": "Cerrada - Venta Concretada" if is_sale else ("Calificada - No cerrada" if is_qualified else "Atendida - Descartada"),
            "reservation": "Confirmada" if is_sale else ("Tentativa" if is_qualified and random.random() < 0.3 else "No"),
            "sale_completed": is_sale,
            "sale_value": 25.0 if is_sale else 0.0,
            "loss_reason": None if is_sale else random.choice(loss_reasons)
        }
        whatsapp_chats.append(chat_obj)
        
        if is_sale:
            conv_obj = {
                "conversion_id": f"SLS-{len(conversions_list)+1:03d}",
                "conversation_id": conv_id,
                "journey_id": journey_id,
                "channel_source": chosen_ch,
                "campaign_name": ch_info["camp"],
                "date": c_date,
                "product": "Caja Turística Sabores del Chimborazo (20 oz)",
                "quantity": 1,
                "amount": 25.0,
                "payment_method": random.choice(["Transferencia Banco Pichincha", "Deuna / QR", "Efectivo retiro local"]),
                "attributed": has_code
            }
            conversions_list.append(conv_obj)
            
        chat_counter += 1

# Agregar en crudo 1 venta duplicada deliberada y 2 fuera de período para auditoría
raw_conversions_list = list(conversions_list)
raw_conversions_list.append({
    "conversion_id": "SLS-DUP-01",
    "conversation_id": "WA-2026-0044",
    "journey_id": "JRN-2026-0044",
    "channel_source": "instagram",
    "campaign_name": "regalo_nov",
    "date": "2026-11-14",
    "product": "Caja Turística Sabores del Chimborazo (20 oz)",
    "quantity": 1,
    "amount": 25.0,
    "payment_method": "Transferencia Banco Pichincha",
    "attributed": True,
    "note": "DUPLICADO DE AUDITORIA: Mismo comprobante que SLS-008"
})
raw_conversions_list.append({
    "conversion_id": "SLS-OUT-01",
    "conversation_id": "WA-2026-0391",
    "journey_id": "JRN-2026-0391",
    "channel_source": "google",
    "campaign_name": "busqueda_dulces",
    "date": "2026-12-02",
    "product": "Caja Turística Sabores del Chimborazo (20 oz)",
    "quantity": 1,
    "amount": 25.0,
    "payment_method": "Deuna / QR",
    "attributed": True,
    "note": "FUERA DE PERIODO: Venta registrada en diciembre"
})

with open(f'{base_path}/whatsapp_chats.json', 'w', encoding='utf-8') as f:
    json.dump(whatsapp_chats, f, indent=2, ensure_ascii=False)

with open(f'{base_path}/conversions.json', 'w', encoding='utf-8') as f:
    json.dump({
        "clean_sales_count": len(conversions_list),
        "clean_total_revenue": sum(c["amount"] for c in conversions_list),
        "raw_sales_count": len(raw_conversions_list),
        "sales": raw_conversions_list
    }, f, indent=2, ensure_ascii=False)

# 6. GA4 Events Aggregated & Sessions
ga4_events = {
    "total_sessions": 4500,
    "event_totals": {
        "session_start": 4500,
        "page_view": 6840,
        "user_engagement": 3610,
        "scroll": 2790,
        "click_whatsapp": 900
    },
    "by_channel": {
        "Facebook": {"sessions": 1080, "click_whatsapp": 216, "bounce_rate": "52.4%", "avg_duration_sec": 78},
        "Instagram": {"sessions": 1350, "click_whatsapp": 324, "bounce_rate": "44.8%", "avg_duration_sec": 95},
        "TikTok": {"sessions": 1620, "click_whatsapp": 243, "bounce_rate": "68.2%", "avg_duration_sec": 41},
        "Google Ads": {"sessions": 450, "click_whatsapp": 117, "bounce_rate": "38.5%", "avg_duration_sec": 112}
    },
    "by_device": {
        "Móvil": {"sessions": 3060, "click_whatsapp": 520, "click_rate": "17.0%", "bounce_rate": "58.4%"},
        "Computadora": {"sessions": 1080, "click_whatsapp": 310, "click_rate": "28.7%", "bounce_rate": "39.1%"},
        "Tableta": {"sessions": 360, "click_whatsapp": 70, "click_rate": "19.4%", "bounce_rate": "49.5%"}
    }
}

with open(f'{base_path}/ga4_events.json', 'w', encoding='utf-8') as f:
    json.dump(ga4_events, f, indent=2, ensure_ascii=False)

# 7. Ground Truth Funnels (5 Funnels)
funnels_ground_truth = {
    "Total": {
        "channel": "Consolidado General",
        "impressions": 100000,
        "clicks": 5000,
        "sessions": 4500,
        "wa_clicks": 900,
        "conversations": 360,
        "qualified": 180,
        "sales": 54,
        "cost": 600.0,
        "revenue": 1350.0
    },
    "Facebook": {
        "channel": "Facebook Ads",
        "impressions": 30000,
        "clicks": 1200,
        "sessions": 1080,
        "wa_clicks": 216,
        "conversations": 90,
        "qualified": 45,
        "sales": 12,
        "cost": 150.0,
        "revenue": 300.0
    },
    "Instagram": {
        "channel": "Instagram Ads",
        "impressions": 25000,
        "clicks": 1500,
        "sessions": 1350,
        "wa_clicks": 324,
        "conversations": 135,
        "qualified": 65,
        "sales": 18,
        "cost": 180.0,
        "revenue": 450.0
    },
    "TikTok": {
        "channel": "TikTok Ads",
        "impressions": 35000,
        "clicks": 1800,
        "sessions": 1620,
        "wa_clicks": 243,
        "conversations": 72,
        "qualified": 30,
        "sales": 6,
        "cost": 120.0,
        "revenue": 150.0
    },
    "Google Ads": {
        "channel": "Google Ads",
        "impressions": 10000,
        "clicks": 500,
        "sessions": 450,
        "wa_clicks": 117,
        "conversations": 63,
        "qualified": 40,
        "sales": 18,
        "cost": 150.0,
        "revenue": 450.0
    }
}

# 8. Master Consolidated File DATOS_SIMULACION_CONVERSION.json
consolidated = {
    "meta": {
        "version": "2.0",
        "system": "CONVERSION LAB - Laboratorio Universitario de Conversión Digital",
        "company": "Dulces Andinos Riobamba",
        "period": "30 días (01 nov 2026 - 30 nov 2026)",
        "currency": "USD",
        "unit_price": 25.0,
        "unit_variable_cost": 10.0,
        "initial_budget": 600.0,
        "additional_strategy_budget": 300.0
    },
    "objectives": objectives,
    "glossary": glossary,
    "landing_pages": landing_pages,
    "campaigns_summary": campaign_configs,
    "campaign_daily_sample": daily_campaign_records[:30],
    "raw_campaign_records_count": len(daily_campaign_records),
    "ga4_events": ga4_events,
    "whatsapp_summary": {
        "total_conversations": 360,
        "qualified_opportunities": 180,
        "total_sales": 54,
        "conversion_rate": "15.0%",
        "time_segments": chat_segments
    },
    "whatsapp_chats_sample": whatsapp_chats[:60],
    "raw_conversions_sample": raw_conversions_list[:25],
    "funnels_ground_truth": funnels_ground_truth
}

with open('C:/Users/HOME/Desktop/PRACTICAS 8CTAVO SEMESTRE/PRACTICA 3 CONVERSION LAB/DATOS_SIMULACION_CONVERSION.json', 'w', encoding='utf-8') as f:
    json.dump(consolidated, f, indent=2, ensure_ascii=False)

print("DATOS_SIMULACION_CONVERSION.json v2.0 generado con éxito.")
