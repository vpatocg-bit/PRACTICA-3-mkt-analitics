# CONVERSION LAB v3.0
### Simulador Universitario de Análisis y Optimización del Embudo de Conversión Digital
**Asignatura:** Métricas de Rendimiento y Herramientas de Analítica Web  
**Nivel:** Octavo Semestre de Marketing  
**Práctica 3:** Análisis del embudo de conversión  
**Duración:** 15 minutos  
**Calificación Oficial:** 10 puntos  
**Ecosistema:** Práctica 1: SEO LAB | Práctica 2: SOCIAL ANALYTICS LAB | Práctica 3: CONVERSION LAB v3.0

---

## Estructura Académica y Flujo de Trabajo en 4 Pestañas

CONVERSION LAB v3.0 consolida el laboratorio universitario en una experiencia ágil, rigurosa y profesional estructurada en 4 pestañas de trabajo:

1. **Pantalla de Bienvenida:**
   - Identificación de los 19 estudiantes oficiales mediante menú desplegable (Apellidos y Nombres).
   - Asignación empresarial automática: *Dulces Andinos Riobamba* (venta de cajas artesanales de dulces tradicionales a $25 USD).
   - Contextualización del problema: $600 USD de inversión publicitaria en 30 días, alto volumen de tráfico (4.500 sesiones) pero solo 54 ventas finales (1.20% de conversión).
   - Cronómetro global de 15 minutos con persistencia en `localStorage`, alertas visuales a los 3 min y 1 min, y autobloqueo al expirar.

2. **Pestaña 1 — Verificar Información (2 puntos, ~3 min):**
   - Laboratorio de calidad de datos con 10 registros auditables procedentes de Meta Ads, TikTok Ads, Google Ads, GA4, WhatsApp Business y Sistema de Facturación.
   - Presencia de inconsistencias deliberadas (parámetros UTM rotos, duplicaciones de leads, transacciones sin atribución o no completadas).
   - Clasificación formal del estudiante (*Válido / Corregir / Descartar*) con justificación técnica y registro en la Bitácora de Depuración.
   - Sin botones que revelen la solución ni corrección automática.

3. **Pestaña 2 — Recolectar Información (2 puntos, ~3 min):**
   - Base de datos histórica simulada de 30 días con selector de 6 fuentes y variables técnicas pertinentes junto a distractores irrelevantes.
   - Justificación de pertinencia evaluada internamente contra glosario de analítica digital.
   - Generación de la bandeja de trabajo **"MI BASE DE DATOS"** con exportación real a Excel (.xlsx) y CSV.

4. **Pestaña 3 — Analizar Información (3 puntos, ~5 min):**
   - Construcción del embudo general consolidado obligatorio (Sesiones $\rightarrow$ Clics WhatsApp $\rightarrow$ Conversaciones Iniciadas $\rightarrow$ Leads Calificados $\rightarrow$ Ventas Cerradas) a partir de inputs numéricos vacíos.
   - Renderizado del gráfico de embudo y cálculo automático de retenciones y pérdidas únicamente a partir de las cifras digitadas por el estudiante.
   - Constructor de fórmulas analíticas para 5 métricas clave (CTR, Tasa de Abandono, Tasa de Conversión Final, CPA, ROAS) y 1 cálculo comparativo entre canales.
   - Diagnóstico del cuello de botella principal (caída crítica del 60% entre clics en web y chats efectivos) y comparación de desempeño de canales.

5. **Pestaña 4 — Tomar Decisiones (3 puntos, ~4 min):**
   - Desafío gerencial con presupuesto estricto de **$150 USD** (validación $\le \$150$).
   - Catálogo de 6 alternativas estratégicas de optimización (costos de $50 a $100 USD), máximo 2 seleccionables.
   - Formulación de decisión estratégica vinculando problema identificado, estrategia, 2 evidencias numéricas obligatorias del caso, justificación técnica y KPI de control.
   - Proyección de impacto en ventas, ingresos, costo y margen neto incremental.
   - Recomendación gerencial fundamentada (Mantener, Modificar o Descartar la estrategia actual).

---

## Consola Docente y Seguridad

- **Acceso:** Botón con candado en la cabecera superior derecha.
- **PIN de Seguridad:** `1628` (con campo neutral `PIN docente` sin revelar la contraseña).
- **Controles Disponibles:**
  - Selector de Dificultad: *Básico*, *Intermedio*, *Alto*.
  - Selector de Modalidad: *Individual* o *Grupal*.
  - Visualización de la rúbrica de evaluación sobre 10 puntos (2 + 2 + 3 + 3).
  - Consulta del Ground Truth analítico y claves de depuración.

---

## Ejecución

1. **Modo Directo en Navegador (Recomendado):**
   - Haz doble clic en `run_simulator.bat` o `iniciar_simulador.bat`.
   - Abre `index.html` de inmediato en tu navegador habitual de forma offline.

2. **Verificación de Pruebas Unitarias:**
   - Ejecuta: `python -m unittest discover -s tests -v`
   - 10/10 pruebas de aceptación universitaria aprobadas.
