# San Martín Tourism Lead Engine

Sistema experimental para generar y vender leads turísticos en San Martín de los Andes (Argentina).

El objetivo es validar un modelo simple: **captar turistas → conectar con negocios locales → cobrar por lead**.

## 1. Objetivo del proyecto

Construir un sistema capaz de generar $50–$200 USD mensuales con:

- ✅ cero inversión inicial
- ✅ herramientas gratuitas
- ✅ automatización progresiva

## 2. Nicho MVP

**Sector elegido:**
Cabañas y alojamientos turísticos

**Ubicación:**
- San Martín de los Andes
- Neuquén
- Argentina

**Razones:**
- alta demanda turística
- ticket alto ($5-$20 por lead)
- negocios con marketing digital limitado

## 3. Arquitectura del sistema

Flujo básico:

```
Turista buscando alojamiento
        ↓
encuentra contenido o formulario
        ↓
deja su consulta
        ↓
el lead se envía a cabañas locales
        ↓
las cabañas pagan por recibir el contacto
```

## 4. Fases del proyecto

### Fase 0 — Exploración

**Objetivo:** Identificar y mapear negocios de alojamiento.

**Acciones:**
- recopilar cabañas
- obtener teléfonos
- registrar emails
- construir dataset inicial

**Output esperado:** dataset de 50–100 alojamientos.

### Fase 1 — MVP manual

**Objetivo:** Generar los primeros leads manualmente.

**Sistema:**
- formulario para turistas
- contacto manual con cabañas
- envío manual de leads

**Meta:** validar que al menos 1 negocio esté dispuesto a pagar por leads.

### Fase 2 — Captura de turistas

**Fuentes gratuitas:**
- grupos de Facebook de viajes
- Reddit
- Pinterest
- SEO básico

**Contenido inicial:**
- guía de cabañas
- recomendaciones de alojamiento
- formulario de contacto

### Fase 3 — Automatización

**Automatización de procesos:**
- scraping de negocios
- almacenamiento de leads
- envío automático a proveedores

**Herramientas posibles:**
- Python
- Google Forms
- Zapier / Make

### Fase 4 — Escalado

Una vez validado el modelo, expandir a otros nichos turísticos:
- excursiones
- alquiler de ski
- transfers al aeropuerto
- pesca con mosca

## 5. Métricas clave

Para validar el sistema:
- leads generados por mes
- tasa de respuesta de negocios
- precio por lead
- ingresos mensuales

## 6. Meta inicial

**Primer objetivo del proyecto:**

- **10 leads turísticos / mes**
- Si cada lead se vende a $5: **ingreso esperado: $50 mensuales**

## 7. Próximos pasos

- [ ] construir dataset de cabañas
- [ ] crear formulario de turistas
- [ ] contactar negocios locales
- [ ] validar disposición de pago

## 8. Estructura del repositorio

```
sanmartin-tourism-leads/
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── mvp.md
│   ├── lead-generation.md
│   └── automation.md
├── data/
│   └── cabins_dataset.csv
├── scripts/
│   └── maps_scraper.py
└── forms/
    └── tourist_form_template.md
```

## 9. Tecnologías

- Python 3.x para scraping y automatización
- Google Forms para captura de leads
- CSV para almacenamiento inicial de datos

---

**Estado del proyecto:** En desarrollo - Fase 0 (Exploración)

**Última actualización:** Marzo 2026
