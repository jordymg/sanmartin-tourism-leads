# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.1.0] - 2026-03-08

### Agregado - Configuración inicial del proyecto

#### Estructura del repositorio
- ✅ Creada estructura de directorios base:
  - `/docs` - Documentación del proyecto
  - `/data` - Datasets de cabañas
  - `/scripts` - Scripts de automatización
  - `/forms` - Plantillas de formularios

#### Documentación
- ✅ `README.md` - Documentación principal del proyecto
  - Objetivo y metas del sistema
  - Descripción del nicho MVP (cabañas en San Martín de los Andes)
  - Arquitectura del flujo de leads
  - Fases del proyecto (0-4)
  - Métricas clave y objetivos iniciales

- ✅ `docs/mvp.md` - Especificaciones del MVP
  - Objetivo de validación del modelo de negocio
  - Componentes del MVP (dataset, formulario, proceso manual)
  - Métricas de éxito
  - Plan de siguiente fase

- ✅ `docs/lead-generation.md` - Estrategia de generación de leads
  - Definición de lead turístico de calidad
  - Modelo de precios por tipo de lead
  - Fuentes de tráfico (orgánico, SEO, redes sociales)
  - Proceso de captura y calificación
  - Plan de escalabilidad

- ✅ `docs/automation.md` - Roadmap de automatización
  - Fases de automatización (manual → básica → completa)
  - Stack tecnológico recomendado
  - Herramientas para scraping, gestión y distribución
  - Costos estimados por fase
  - KPIs a trackear

#### Scripts y herramientas
- ✅ `scripts/maps_scraper.py` - Scraper de Google Maps
  - Extrae datos de cabañas (nombre, teléfono, web, dirección)
  - Usa Selenium para navegación automatizada
  - Guarda resultados en CSV
  - Soporta hasta 100 resultados por búsqueda

- ✅ `scripts/requirements.txt` - Dependencias de Python
  - selenium==4.18.1
  - webdriver-manager==4.0.1

#### Formularios
- ✅ `forms/tourist_form_template.md` - Plantilla de formulario para turistas
  - Estructura completa para Google Forms
  - 10 preguntas optimizadas para calificar leads
  - Configuración de notificaciones y Google Sheets
  - Guía de integración y seguimiento

#### Control de versiones
- ✅ Inicializado repositorio Git
- ✅ Creado archivo `CHANGELOG.md` para tracking de cambios

---

## [Próximas versiones]

### [0.2.0] - Planificado
- [ ] Crear archivo `.gitignore` para Python
- [ ] Ejecutar primer scraping de cabañas
- [ ] Generar dataset inicial (50+ cabañas)
- [ ] Configurar Google Form en producción
- [ ] Integrar Google Sheets con notificaciones

### [0.3.0] - Planificado
- [ ] Contactar primeras 10 cabañas para validación
- [ ] Documentar respuestas y feedback
- [ ] Ajustar pricing según mercado
- [ ] Crear plantillas de email para envío de leads

### [1.0.0] - MVP Validado
- [ ] Primer lead generado y vendido
- [ ] Modelo de pricing confirmado
- [ ] Proceso documentado completamente
- [ ] Automatización básica implementada

---

## Leyenda

- `Agregado` - Nueva funcionalidad
- `Cambiado` - Cambios en funcionalidad existente
- `Deprecado` - Funcionalidad que será eliminada
- `Eliminado` - Funcionalidad eliminada
- `Corregido` - Corrección de bugs
- `Seguridad` - Vulnerabilidades corregidas

---

**Última actualización:** 2026-03-08
