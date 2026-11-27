# SOLUCIONARIO MAESTRO OFICIAL Y GUÍA PEDAGÓGICA DOCENTE · CONVERSION LAB v3.0
### Documento Confidencial Exclusivo para el Docente Universitario
**Asignatura:** Métricas de Rendimiento y Herramientas de Analítica Web  
**Nivel:** Octavo Semestre de Marketing  
**Práctica 3:** Análisis y Optimización del Embudo de Conversión (Versión Práctica de 15 Minutos)  
**Calificación Oficial:** 10.0 Puntos Académicos  
**PIN de Seguridad Consola Docente:** `1628`  
**Empresa Asignada:** *Dulces Andinos Riobamba* (Cajas gourmet artesanales a $25 USD la unidad)

---

## 0. FICHA TÉCNICA DE MAGNITUDES BASE (30 DÍAS HISTÓRICOS)

| Indicador General | Cifra Exacta | Criterio de Verificación Analítica |
| :--- | :---: | :--- |
| **Inversión Publicitaria Total** | **$600.00 USD** | Distribuido en 4 canales: Facebook ($150), Instagram ($180), TikTok ($120), Google Ads ($150). |
| **Impresiones Totales** | **100.000** | Alcance consolidado de campañas. |
| **Clics Totales al Anuncio** | **5.000** | CTR promedio global: **5.00%**. |
| **Sesiones GA4 Atribuidas** | **4.500** | Tasa de llegada efectiva: **90.0%** (10% rebote técnico o latencia). |
| **Clics en Botón de WhatsApp** | **900** | Tasa de microconversión en landing: **20.0%** (Abandono en web: 80.0%). |
| **Conversaciones Iniciadas en Chat** | **360** | Tasa de transferencia: **40.0%** (**FUGA CRÍTICA: 60.0% / 540 usuarios perdidos**). |
| **Prospectos Calificados** | **180** | Tasa de calificación: **50.0%** (50.0% chats informativos o sin intención de compra). |
| **Ventas Cerradas Finales** | **54** | Tasa de cierre de calificados: **30.0%** · Tasa global sesión-venta: **1.20%**. |
| **Facturación Comercial Total** | **$1.350.00 USD** | 54 ventas $\times$ $25.00 USD (Margen bruto unitario: $15 USD tras $10 costo dulce). |
| **CPA Promedio Global** | **$11.11 USD** | Inversión $600 / 54 ventas. |
| **ROAS Consolidado Global** | **2.25x** | Facturación $1.350 / Inversión $600. |

---

## ETAPA 1: VERIFICAR INFORMACIÓN Y DIAGNÓSTICO ESTRATÉGICO (2.0 PUNTOS)

### 1.1 Selección del Objetivo Estratégico (0.4 pts)
- **QUÉ DEBE CONTESTAR:** El estudiante debe elegir **únicamente 1 objetivo** entre los 5 disponibles. Aunque todos son formalmente admisibles, los dos que abordan el mayor valor financiero son:
  - `OBJ-1`: Fuga Crítica en Transferencia Web-WhatsApp (pérdida del 60.0%).
  - `OBJ-2`: Eficiencia Publicitaria y Reducción de CPA en TikTok ($20.00 USD/venta).
- **POR QUÉ DEBE CONTESTAR ESO:** Porque la fuga del 60% destruye el valor del tráfico de $600 USD antes de llegar al canal comercial, mientras que TikTok consume el 20% del presupuesto para aportar solo el 11% de las ventas.
- **CRITERIO DOCENTE:** Otorgar 0.4 pts por elegir 1 objetivo.

---

### 1.2 Jerarquización de Problemáticas y Alineación Causa Raíz (0.6 pts)
- **QUÉ DEBE CONTESTAR:** El estudiante debe ordenar las 5 problemáticas del 1 al 5 y vincular en el selector de causa raíz la problemática que corresponde directamente a su objetivo:
  - Si eligió `OBJ-1` $\rightarrow$ Causa Raíz obligatoria: **`PROB-1` (Fuga 60% en Transferencia Web a WhatsApp)** asignada con **Prioridad 1**.
  - Si eligió `OBJ-2` $\rightarrow$ Causa Raíz obligatoria: **`PROB-2` (CPA $20 en TikTok Ads)** asignada con **Prioridad 1**.
  - Si eligió `OBJ-3` $\rightarrow$ Causa Raíz obligatoria: **`PROB-3` (Google Ads con ROAS 3.0x subutilizado)** asignada con **Prioridad 1**.
  - Si eligió `OBJ-4` $\rightarrow$ Causa Raíz obligatoria: **`PROB-4` (50% chats no calificados y demora en WhatsApp)** asignada con **Prioridad 1**.
  - Si eligió `OBJ-5` $\rightarrow$ Causa Raíz obligatoria: **`PROB-5` (Atribución UTM inconsistente y dobles clics)** asignada con **Prioridad 1**.
- **POR QUÉ DEBE CONTESTAR ESO:** Hay una relación directa e ineludible de causa-efecto entre el objetivo que se pretende lograr y la problemática principal que se debe resolver. Si un alumno dice que su objetivo es reducir la fuga de WhatsApp (`OBJ-1`) pero clasifica como Prioridad 1 el etiquetado UTM (`PROB-5`), denota una severa inconsistencia conceptual.
- **CRITERIO DOCENTE:** 0.4 pts por coincidencia exacta entre Objetivo y Causa Raíz en Prioridad 1 + 0.2 pts por jerarquizar del 1 al 5 sin duplicar prioridades.

---

### 1.3 Fundamentación Analítica de la Prioridad #1 (0.6 pts)
- **QUÉ DEBE CONTESTAR:** Un párrafo argumentativo estructurado (mínimo 15 palabras válidas) con las palabras clave de su objetivo y al menos **2 cifras cuantitativas del caso**:
  > *Respuesta Modelo Aprobada (para OBJ-1 / PROB-1):*  
  > "Se asigna la Prioridad 1 a PROB-1 porque la pérdida del 60% entre los 900 clics de la landing page y las 360 conversaciones iniciadas representa 540 clientes potenciales perdidos antes del contacto comercial, destruyendo el retorno del presupuesto publicitario de $600 USD invertido."
- **POR QUÉ DEBE CONTESTAR ESO:** En analítica digital las decisiones gerenciales se sustentan en la magnitud cuantitativa de la pérdida comercial (volumen y dinero) y no en suposiciones estéticas o cualitativas vagas.
- **CRITERIO DOCENTE:** 0.6 pts si incluye las palabras clave del objetivo y al menos 1-2 números. Si escribe texto basura (ej. `F F FFF...`) o divagaciones sin conceptos técnicos, calificar con **0.0 / 0.6 pts**.

---

### 1.4 Auditoría de Trazabilidad Técnica (5 Registros) (0.4 pts)
- **QUÉ DEBE CONTESTAR Y POR QUÉ:**
  1. `AUD-01` (Facebook UTM): *Anomalía a Corregir* $\rightarrow$ **Por qué:** Mayúsculas y espacios en `PROMO LOCAL FB` fragmentan las sesiones en GA4. Se debe estandarizar a minúsculas sin espacios.
  2. `AUD-02` (GA4 Doble Clic): *Anomalía a Corregir* $\rightarrow$ **Por qué:** Dos eventos en 0.8s corresponden a una doble pulsación accidental del usuario. Se debe aplicar deduplicación técnica con ventana de 1s.
  3. `AUD-03` (WhatsApp Huérfano): *Anomalía a Corregir* $\rightarrow$ **Por qué:** Sin código identificador, la venta no puede atribuirse al anuncio que la originó. Se debe prellenar el mensaje en el enlace wa.me.
  4. `AUD-04` (Venta Rechazada): *Registro a Descartar* $\rightarrow$ **Por qué:** Un pedido con 'Pago Rechazado' no constituye facturación real. Si se computa, infla falsamente los ingresos y el ROAS.
  5. `AUD-05` (TikTok Latencia): *Anomalía a Corregir* $\rightarrow$ **Por qué:** 9 segundos de carga móvil genera abandono antes de que GA4 active `session_start`. Se debe optimizar el CDN de la página.
- **CRITERIO DOCENTE:** 0.4 pts por clasificar la muestra técnica correctamente.

---

## ETAPA 2: RECOLECTAR INFORMACIÓN Y ASIGNACIÓN ($150 USD) (2.0 PUNTOS)

### 2.1 Selección de Canales Prioritarios y Etapa del Embudo (0.8 pts)
- **QUÉ DEBE CONTESTAR:**
  - **Canales Seleccionados (Máximo 2):** **Google Ads** + **Instagram Ads** (o concentración en Google Ads).
  - **Etapa de Intervención:** *3. Transferencia a Conversación (Clic WA -> Chat Efectivo)* o *2. Retención en Landing Page*.
- **POR QUÉ DEBE CONTESTAR ESO:**
  1. **Google Ads** es el canal más eficiente de la empresa: generó 18 ventas con solo $150 de inversión, logrando un **CPA líder de $8.33 USD** y un **ROAS de 3.0x**. Instagram es el segundo canal más eficiente (18 ventas, CPA de $10.00 USD).
  2. **Error Grave a Penalizar:** Seleccionar TikTok Ads para inyectar más presupuesto. TikTok demostró ser el canal más costoso e ineficiente con un CPA de $20.00 USD (casi el triple de Google) y apenas 6 ventas para $120 invertidos.
  3. **Etapa del Embudo:** Atacar la Transferencia a WhatsApp o la Landing Page resuelve el cuello de botella donde se pierde el 60% y 80% de los usuarios. Intervenir en Adquisición (anuncios) cuando la web pierde el 60% significa botar el dinero.
- **CRITERIO DOCENTE:** 0.8 pts si selecciona 1 o 2 canales viables (Google/Instagram/Facebook) y una etapa de conversión pertinente.

---

### 2.2 Justificación de Inversión con 2 Métricas Obligatorias (1.2 pts)
- **QUÉ DEBE CONTESTAR:** Párrafo argumentativo que cite explícitamente al menos **dos métricas cuantitativas** de la tabla histórica:
  > *Respuesta Modelo Aprobada:*  
  > "Se asigna el presupuesto a Google Ads porque demostró ser el canal más rentable con un CPA de $8.33 USD y 18 ventas sobre 500 clics (ROAS 3.0x), complementado con Instagram que generó 18 ventas con CPA de $10.00 USD, a diferencia de TikTok que consumió $120 USD para apenas 6 ventas con un CPA ineficiente de $20.00 USD."
- **POR QUÉ DEBE CONTESTAR ESO:** Justifica la asignación financiera mediante el costo de oportunidad y la rentabilidad marginal de cada canal publicitario.
- **CRITERIO DOCENTE:** 1.2 pts si incluye los 2 datos numéricos exactos y justifica la elección. Si omite números o escribe relleno $\rightarrow$ **0.0 / 1.2 pts**.

---

## ETAPA 3: ANALIZAR INFORMACIÓN — EMBUDO Y FÓRMULAS (3.0 PUNTOS)

### 3.1 Cantidades del Embudo Consolidado (0.6 pts)
- **QUÉ DEBE CONTESTAR:**
  - Sesiones GA4: **4.500**
  - Clics Botón WhatsApp: **900**
  - Chats Efectivos Iniciados: **360**
  - Leads Calificados: **180**
  - Ventas Cerradas: **54**
- **POR QUÉ DEBE CONTESTAR ESO:** Son las cifras exactas consolidadas de los 30 días de operación de Dulces Andinos.
- **CRITERIO DOCENTE:** 0.6 pts (0.12 pts por cada cantidad correcta con tolerancia ±5%).

---

### 3.2 Resolución Matemática de los 3 Cálculos por Objetivo (1.2 pts)
- **QUÉ DEBE CONTESTAR Y POR QUÉ SEGÚN EL OBJETIVO ELEGIDO:**

#### Si eligió OBJ-1 (Fuga Transferencia Web-WA):
1. **Tasa de Fuga Clic a Chat:**  
   $$\text{Tasa de Fuga} = \left(\frac{900 - 360}{900}\right) \times 100 = \mathbf{60.0\%}$$  
   *Por qué:* Revela que 6 de cada 10 usuarios que pulsan el botón no llegan a abrir el chat.
2. **Pérdida Absoluta de Prospectos:**  
   $$\text{Pérdida} = 900 - 360 = \mathbf{540\text{ prospectos perdidos}}$$  
   *Por qué:* Cuantifica el volumen humano de clientes interesados que abandonó en la redirección.
3. **Conversión Global Sesión-Venta:**  
   $$\text{Conversión Global} = \left(\frac{54}{4.500}\right) \times 100 = \mathbf{1.20\%}$$  
   *Por qué:* Mide la eficiencia terminal de todo el tráfico que visitó el sitio web.

#### Si eligió OBJ-2 (Eficiencia TikTok y Reducción CPA):
1. **CPA TikTok Ads:** $\frac{\$120}{6} = \mathbf{\$20.00\text{ USD}}$ (*Por qué:* Adquirir 1 cliente en TikTok cuesta $20 de pauta sobre un ticket de $25).
2. **CPA Google Ads:** $\frac{\$150}{18} = \mathbf{\$8.33\text{ USD}}$ (*Por qué:* Demuestra que Google adquiere clientes a menos de la mitad del costo promedio).
3. **Factor de Sobrecosto (TK vs GO):** $\frac{\$20.00}{\$8.33} = \mathbf{2.40x\text{ veces}}$ (*Por qué:* Demuestra que TikTok es 2.4 veces más ineficiente que Google).

#### Si eligió OBJ-3 (Escalar Google Ads / Landing):
1. **ROAS Google Ads:** $\frac{18 \times \$25}{\$150} = \frac{\$450}{\$150} = \mathbf{3.00x}$ (*Por qué:* Cada dólar invertido en Google retorna $3 USD en facturación).
2. **Microconversión Landing Google:** $\left(\frac{144}{630}\right) \times 100 = \mathbf{22.86\%}$ (*Por qué:* Mide la tasa de interacción en la página web).
3. **Tasa Cierre Google (Ventas/Chats):** $\left(\frac{18}{81}\right) \times 100 = \mathbf{22.22\%}$ (*Por qué:* Efectividad comercial cerrando prospectos de búsqueda).

#### Si eligió OBJ-4 (Calificación y Cierre en WA):
1. **Tasa Calificación Chats:** $\left(\frac{180}{360}\right) \times 100 = \mathbf{50.0\%}$ (*Por qué:* La mitad de los chats son consultas sin interés real de compra).
2. **Tasa Cierre Calificados:** $\left(\frac{54}{180}\right) \times 100 = \mathbf{30.0\%}$ (*Por qué:* Eficacia comercial cuando el prospecto sí califica).
3. **Ingreso Medio por Chat:** $\frac{\$1.350}{360} = \mathbf{\$3.75\text{ USD}}$ (*Por qué:* Valor económico promedio que aporta cada conversación iniciada).

#### Si eligió OBJ-5 (Atribución y Calidad Global):
1. **Conversión Sesión a Venta:** $\mathbf{1.20\%}$ | 2. **CPA Consolidado Pauta:** $\mathbf{\$11.11\text{ USD}}$ | 3. **ROAS Global:** $\mathbf{2.25x}$.

- **CRITERIO DOCENTE:** 1.2 pts (0.4 pts por cada cálculo correcto con tolerancia ±5%).

---

### 3.3 Detección del Cuello de Botella y Diagnóstico Cuantitativo (1.2 pts)
- **QUÉ DEBE CONTESTAR:**
  - **Tramo Crítico:** *Clics WA -> Chats Efectivos (60% de fuga en transferencia hacia WhatsApp)*.
  - **Canal más Ineficiente:** *TikTok Ads* (CPA $20.00 USD con solo 6 ventas).
  - **Diagnóstico:** Texto analítico que sustente la respuesta citando al menos 2 evidencias numéricas:
    > *"El cuello de botella principal ocurre en la transferencia hacia WhatsApp, donde el 60% de los usuarios que hicieron clic en la web (540 de 900) no llegaron a iniciar la conversación por fricción del enlace o demora móvil. Al mismo tiempo, TikTok representa el canal más deficiente con un CPA de $20.00 USD frente a los $8.33 USD de Google Ads, desperdiciando $120 USD de pauta."*
- **POR QUÉ DEBE CONTESTAR ESO:** Ningún otro tramo del embudo destruye 540 usuarios de golpe en un solo paso técnico. Identificarlo demuestra capacidad diagnóstica profesional.
- **CRITERIO DOCENTE:** 0.4 pts por selección del tramo crítico + 0.8 pts por diagnóstico con 2 evidencias numéricas y palabras clave.

---

## ETAPA 4: TOMAR DECISIONES, PROYECCIÓN Y DICTAMEN GERENCIAL (3.0 PUNTOS)

### 4.1 Selección de Intervenciones y KPI de Control (1.0 pt)
- **QUÉ DEBE CONTESTAR:**
  - **Combinación Óptima A ($150 USD):** `INT-01: Rediseño Mobile ($80)` + `INT-03: Bot de Calificación ($70)`. (+17 ventas proyectadas).
  - **Combinación Óptima B ($150 USD):** `INT-04: Reasignación Google ($100)` + `INT-02: Mensaje Prellenado ($50)`. (+17 ventas proyectadas).
  - **Combinación Viable C ($140 USD):** `INT-01: Rediseño Mobile ($80)` + `INT-05: Protocolo Cierre ($60)`. (+16 ventas proyectadas).
  - **KPI Primario:** *Tasa de Transferencia Clic WA a Chat Efectivo (%)* | **Meta:** Subir de 40% a 65% | **Frecuencia:** Semanal.
- **POR QUÉ DEBE CONTESTAR ESO:** Resuelven directamente los cuellos de botella clave (UX móvil, transferencia wa.me y filtrado de chats) sin exceder el presupuesto estricto de $150 USD.
- **CRITERIO DOCENTE:** 0.5 pts por intervenciones viables $\le \$150\text{ USD}$ + 0.5 pts por KPI con meta cuantitativa y frecuencia.

---

### 4.2 Modelo de Proyección Determinístico y Margen Neto Incremental (0.8 pts)
- **QUÉ DEBE CONTESTAR (Cálculo Financiero Resuelto):**

| Concepto Financiero | Línea Base (30 Días) | Proyección Opt. A/B | Variación Incremental |
| :--- | :---: | :---: | :---: |
| **Ventas Totales** | 54 cajas | 71 cajas | **+17 cajas adicionales** |
| **Facturación ($25 USD)** | $1.350.00 USD | $1.775.00 USD | **+$425.00 USD adicionales** |
| **Costo Inversión ($600 + Int.)** | $600.00 USD | $750.00 USD | **+$150.00 USD de intervención** |
| **Margen Bruto Incremental (17 $\times$ $15 USD)** | -- | -- | **+$255.00 USD** |
| **Margen Neto Incremental ($255 - $150)** | -- | -- | **+$105.00 USD Netos Ganados** |

$$\text{Margen Bruto Unitario} = \$25\text{ (Precio)} - \$10\text{ (Costo de Producción)} = \$15\text{ USD por caja}$$
$$\text{Margen Bruto Incremental} = 17\text{ ventas adicionales} \times \$15 = \$255.00\text{ USD}$$
$$\text{Margen Neto Incremental} = \$255.00 - \$150.00\text{ (Costo de Intervención)} = \mathbf{+\$105.00\text{ USD Netos}}$$

- **POR QUÉ DEBE CONTESTAR ESO:** Demuestra con rigor contable que la inversión de $150 USD es autofinanciable y superavitaria, aportando ganancia neta real a la empresa.
- **CRITERIO DOCENTE:** 0.8 pts por ejecutar la proyección determinística en el simulador.

---

### 4.3 Dictamen Gerencial: Evaluación de Conveniencia y Riesgos (1.2 pts)
- **QUÉ DEBE CONTESTAR:**
  - **Evaluación Crítica de Riesgos:**  
    *"La inversión adicional de $150 USD es plenamente conveniente porque genera $105 USD de margen neto incremental tras cubrir costos. No obstante, existen dos riesgos operativos críticos: 1) que el taller repostero no cuente con capacidad de producción artesanal para elaborar 17 cajas gourmet adicionales semanales, y 2) que el equipo de WhatsApp se sature en horas pico incrementando la demora de respuesta a más de 15 minutos."*
  - **Recomendación Formal:** **Aprobar la inversión adicional de $150 USD** condicionada a fijar un protocolo de respuesta menor a 5 minutos en WhatsApp y verificar stock de cajas de dulces.
- **POR QUÉ DEBE CONTESTAR ESO:** Un analista de marketing estratégico no solo proyecta números teóricos, sino que anticipa los cuellos de botella operativos que pueden degradar la experiencia del cliente y la entrega del producto.
- **CRITERIO DOCENTE:** 1.2 pts si formula el juicio crítico de conveniencia considerando riesgos operativos y selecciona la recomendación gerencial formal.
