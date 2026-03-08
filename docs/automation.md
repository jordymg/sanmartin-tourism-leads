# Automatización del Sistema

## Fases de automatización

### Fase 1: MVP Manual (Actual)

**Lo que hacemos manualmente:**
- Buscar cabañas en Google Maps
- Registrar datos en CSV
- Recibir formularios por email
- Contactar cabañas por WhatsApp/email
- Enviar consultas manualmente

**Tiempo invertido:** 2-3 horas por semana

### Fase 2: Automatización Básica

**Herramientas gratuitas:**

1. **Google Forms → Google Sheets**
   - Cada respuesta se registra automáticamente
   - Notificaciones por email

2. **Zapier / Make.com (planes gratuitos)**
   - Envío automático de emails
   - Webhooks para notificaciones

**Procesos a automatizar:**
- ✅ Captura de leads → Google Sheets
- ✅ Notificación instantánea al recibir lead
- ⚠️ Envío a cabañas (semi-automático con plantillas)

**Tiempo invertido:** 30-60 minutos por semana

### Fase 3: Automatización Completa

**Stack tecnológico:**

```
Python + Selenium/Playwright
    ↓
Google Maps Scraper (actualización periódica)
    ↓
PostgreSQL / Airtable (base de datos)
    ↓
API propia (Flask/FastAPI)
    ↓
Sistema de distribución de leads
```

**Procesos completamente automatizados:**
- ✅ Scraping periódico de negocios
- ✅ Validación de leads (filtros automáticos)
- ✅ Distribución rotativa a proveedores
- ✅ Tracking de conversiones
- ✅ Facturación automática

**Tiempo invertido:** 2-3 horas al mes (mantenimiento)

## Herramientas recomendadas

### Para scraping:

**Python libraries:**
```python
selenium          # Navegación automatizada
playwright        # Alternativa moderna a Selenium
beautifulsoup4    # Parsing HTML
pandas            # Manipulación de datos
```

**Alternativas no-code:**
- Apify (tiene scrapers de Google Maps pre-hechos)
- Octoparse
- ParseHub

### Para gestión de leads:

**Opción 1: Google Sheets + Zapier**
- Gratis hasta 100 tareas/mes
- Fácil de configurar
- Ideal para MVP

**Opción 2: Airtable**
- Base de datos visual
- Automatizaciones incluidas
- API integrada

**Opción 3: Base de datos propia**
- PostgreSQL o MySQL
- Control total
- Requiere hosting

### Para distribución de leads:

**Email automatizado:**
- SendGrid (100 emails/día gratis)
- Mailgun
- Amazon SES

**WhatsApp (requiere API de negocio):**
- Twilio
- 360Dialog

## Scripts de automatización

### Script 1: Scraper de Google Maps

**Ubicación:** `/scripts/maps_scraper.py`

**Función:**
- Buscar "cabañas en San Martín de los Andes"
- Extraer nombre, teléfono, web, dirección
- Guardar en CSV

**Frecuencia:** Semanal o mensual

### Script 2: Validador de leads

**Función:**
- Verificar que el email sea válido
- Comprobar que las fechas sean futuras
- Clasificar lead como frío/tibio/caliente

### Script 3: Distribuidor de leads

**Función:**
- Tomar lead de Google Sheets
- Enviarlo a 3-5 cabañas del dataset
- Registrar envío para evitar duplicados

## Costos de automatización

### Fase 2 (Básica):
- Google Forms: $0
- Google Sheets: $0
- Zapier Free Plan: $0 (hasta 100 tareas/mes)
- **Total: $0/mes**

### Fase 3 (Completa):
- Hosting (PythonAnywhere, Railway): $5-10/mes
- Base de datos (Supabase, Neon): $0-5/mes
- Email (SendGrid): $0 (plan gratuito)
- **Total: $5-15/mes**

## Roadmap de implementación

### Mes 1: MVP Manual
- Construir dataset
- Validar disposición de pago

### Mes 2: Automatización básica
- Google Forms + Sheets
- Zapier para notificaciones

### Mes 3: Semi-automatización
- Script de scraping
- Plantillas de email

### Mes 4+: Automatización completa
- API propia
- Distribución automática
- Dashboard de métricas

## KPIs a trackear

Una vez automatizado, medir:

- **Leads capturados / semana**
- **Tasa de conversión** (leads → ventas)
- **Precio promedio por lead**
- **Retención de clientes** (cabañas que siguen comprando)
- **CAC** (costo de adquisición por lead)

---

**Objetivo:** Llegar a Fase 3 con $200+ USD/mes de ingresos recurrentes
