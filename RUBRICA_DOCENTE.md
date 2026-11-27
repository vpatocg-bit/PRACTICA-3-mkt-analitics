# CONVERSION LAB v3.0
## Manual de Evaluación y Rúbrica Docente Universitaria

**Asignatura:** Métricas de Rendimiento y Herramientas de Analítica Web  
**Nivel:** Octavo Semestre de Marketing  
**Práctica 3:** Análisis del embudo de conversión  
**Duración:** 15 minutos  
**Calificación Oficial:** 10.0 Puntos Académicos  
**PIN de Acceso a Consola Docente:** `1628`  
**Empresa Asignada:** *Dulces Andinos Riobamba* ($600 inversión, 4.500 sesiones, 54 ventas, $1.350 facturación)

---

## 0. Parámetros de Configuración Pedagógica Docente

Desde la Consola Docente (activada con el PIN `1628`), el profesor puede alternar en tiempo real:

1. **Nivel de Dificultad Académica:**
   - **BÁSICO:** Tolerancia de cálculo ±10%, mínimo 2 términos técnicos por nube obligatoria, bitácora de 2 anomalías, consejos didácticos activos.
   - **INTERMEDIO (Predeterminado):** Tolerancia ±5%, mínimo 3 términos por nube obligatoria, bitácora de 3 anomalías, 2 evidencias numéricas obligatorias en decisiones estratégicas.
   - **ALTO / AVANZADO:** Tolerancia estricta ±1%, mínimo 4 términos técnicos por nube obligatoria, bitácora completa de 4 anomalías, 3 evidencias numéricas y justificación exhaustiva.

2. **Modalidad de Evaluación:**
   - **INDIVIDUAL:** Cada estudiante escoge su nombre y apellido de la nómina oficial de 19 alumnos.
   - **GRUPAL (Equipos de Trabajo):** Evaluación colaborativa por equipos de trabajo con registro de coordinador y exportación unificada.

---

## 1. Tabla de Calificación Académica Oficial (Base 10.0 Puntos)

| Pestaña / Actividad | Duración Est. | Ponderación | Desempeño Esperado y Criterios de Evaluación |
| :--- | :---: | :---: | :--- |
| **01. Verificar Información** | ~3 min | **2.0 pts** | Selecciona 1 objetivo estratégico (0.4 pts). Jerarquiza en la matriz práctica las 5 problemáticas comerciales de la empresa ordenándolas del 1 al 5 y vinculando la causa raíz directamente con el objetivo elegido (0.6 pts). Fundamenta la prioridad con conceptos clave y cifras reales (0.6 pts), y clasifica la muestra técnica de trazabilidad (0.4 pts). |
| **02. Recolectar Información** | ~3 min | **2.0 pts** | Selecciona pertinentemente fuentes y variables necesarias para el análisis del embudo, discriminando distractores irrelevantes. Justifica técnicamente la recolección, construye la bandeja **"MI BASE DE DATOS"** y exporta la información estructurada a Excel (.xlsx) o CSV. |
| **03. Analizar Información** | ~5 min | **3.0 pts** | Registra las cantidades exactas del embudo consolidado (4.500 sesiones $\rightarrow$ 900 clics WA $\rightarrow$ 360 chats $\rightarrow$ 180 calificados $\rightarrow$ 54 ventas). Construye en el laboratorio 5 métricas clave (CTR, Abandono, Conversión Final, CPA, ROAS) y 1 cálculo comparativo entre canales. Diagnostica con precisión el cuello de botella crítico (caída del 60% entre clics y conversaciones) y contrasta la eficiencia de canales. |
| **04. Tomar Decisiones** | ~4 min | **3.0 pts** | Resuelve el desafío gerencial con presupuesto de **$150 USD** (máximo 2 alternativas seleccionadas). Vincula causa raíz con soluciones viables, sustenta la decisión con al menos 2 evidencias numéricas del caso, proyecta ventas, ingresos y margen neto incremental, y emite una recomendación gerencial fundamentada (Mantener, Modificar o Descartar). |
| **TOTAL** | **15 min** | **10.0 pts** | **Nota Final Universitaria** |

---

## 2. Clave Maestra de Datos de Referencia (Confidencial Docente)

### A. Embudo General Consolidado (30 Días)
- **Impresiones Totales:** 100.000
- **Clics Totales:** 5.000 (CTR Global: 5.00%)
- **Sesiones GA4 Atribuidas:** 4.500 (Tasa de llegada web: 90.0%)
- **Clics en Botón de WhatsApp:** 900 (Tasa de microconversión: 20.0%, Abandono web: 80.0%)
- **Conversaciones Efectivas Iniciadas:** 360 (Tasa de transferencia a chat: 40.0%, **Pérdida Crítica: 60.0%**)
- **Leads Calificados (Interés Comercial):** 180 (Tasa de calificación: 50.0%)
- **Ventas Cerradas:** 54 (Conversión de Calificados: 30.0%, Conversión Global Sesión-Venta: 1.20%)
- **Inversión Publicitaria Total:** $600.00 USD
- **Facturación Total (Ticket $25 USD):** $1.350.00 USD (54 $\times$ $25)
- **CPA Global:** $11.11 USD ($600 / 54)
- **ROAS Global:** 2.25x ($1.350 / $600)

### B. Rendimiento Comparativo por Canal
- **Facebook (`promo_local_fb`):**
  - Inversión: $150.00 | Sesiones: 1.080 | Clics WA: 216 | Chats: 90 | Calificados: 45 | Ventas: 12
  - CPA: $12.50 | ROAS: 2.00x | Facturación: $300.00
- **Instagram (`regalo_nov_ig`):**
  - Inversión: $180.00 | Sesiones: 1.350 | Clics WA: 324 | Chats: 135 | Calificados: 65 | Ventas: 18
  - CPA: $10.00 | ROAS: 2.50x | Facturación: $450.00
- **TikTok (`reto_dulce_tk`):**
  - Inversión: $120.00 | Sesiones: 1.440 | Clics WA: 216 | Chats: 54 | Calificados: 20 | Ventas: 6
  - **CPA: $20.00 (El más costoso)** | **ROAS: 1.25x (El más bajo)** | Facturación: $150.00
  - *Diagnóstico del canal:* Alto volumen de tráfico descalificado con fricción severa hacia la compra.
- **Google Ads (`search_artesanal`):**
  - Inversión: $150.00 | Sesiones: 630 | Clics WA: 144 | Chats: 81 | Calificados: 50 | Ventas: 18
  - **CPA: $8.33 (El más eficiente)** | **ROAS: 3.00x (El más rentable)** | Facturación: $450.00
  - *Diagnóstico del canal:* Tráfico con alta intención de búsqueda y máxima tasa de conversión sesión-venta (2.86%).

### C. Catálogo de Alternativas Estratégicas ($150 USD de Presupuesto)
1. **ACT-01: Rediseño UX Mobile en Landing Page** — Costo: $80 USD | Impacto: +30% en clics a WhatsApp
2. **ACT-02: Automatización de Enlace WA con Mensaje Prellenado** — Costo: $50 USD | Impacto: +35% en apertura de chat
3. **ACT-03: Bot de Calificación Rápida y Respuestas Inmediatas** — Costo: $70 USD | Impacto: +25% en conversión de chat a calificado
4. **ACT-04: Reasignación de Pauta de TikTok hacia Google Ads** — Costo: $100 USD | Impacto: +40% en ventas al optimizar tráfico
5. **ACT-05: Protocolo de Seguimiento y Cierre de Ventas en WhatsApp** — Costo: $60 USD | Impacto: +20% en tasa de cierre
6. **ACT-06: Remarketing y Oferta por Tiempo Limitado** — Costo: $90 USD | Impacto: +15% en recuperación de carritos/consultas

*Combinación óptima de mayor impacto dentro del presupuesto:* ACT-01 + ACT-03 ($150) o ACT-02 + ACT-04 ($150) o ACT-01 + ACT-05 ($140).
