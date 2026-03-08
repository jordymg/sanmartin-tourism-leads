# Plantilla de Formulario para Turistas

## Implementación con Google Forms

### Link del formulario
*(Crear en Google Forms y pegar el link aquí)*

---

## Estructura del Formulario

### Título del formulario
**"Encuentra tu cabaña ideal en San Martín de los Andes"**

### Descripción
```
Completa este formulario y te ayudaremos a encontrar el alojamiento perfecto
para tu viaje a San Martín de los Andes.

Recibirás recomendaciones personalizadas de cabañas que se ajusten a tus fechas
y presupuesto.
```

---

## Preguntas del formulario

### 1. Fecha de llegada
**Tipo:** Fecha
**Obligatorio:** Sí
**Ayuda:** ¿Cuándo llegas a San Martín de los Andes?

---

### 2. Fecha de salida
**Tipo:** Fecha
**Obligatorio:** Sí
**Ayuda:** ¿Cuándo te vas?

---

### 3. Cantidad de personas
**Tipo:** Opción múltiple
**Obligatorio:** Sí

Opciones:
- 1-2 personas
- 3-4 personas
- 5-6 personas
- 7 o más personas

---

### 4. Presupuesto por noche (en pesos argentinos)
**Tipo:** Opción múltiple
**Obligatorio:** Sí

Opciones:
- Hasta $30.000
- $30.000 - $50.000
- $50.000 - $80.000
- $80.000 - $120.000
- Más de $120.000

---

### 5. ¿Qué servicios buscas? (puedes elegir varios)
**Tipo:** Casillas de verificación
**Obligatorio:** No

Opciones:
- ✅ WiFi
- ✅ Estacionamiento
- ✅ Parrilla/Quincho
- ✅ Chimenea/Calefacción
- ✅ Cocina equipada
- ✅ Vista a la montaña/lago
- ✅ Admite mascotas
- ✅ Piscina

---

### 6. Preferencias de ubicación
**Tipo:** Opción múltiple
**Obligatorio:** No

Opciones:
- Centro de San Martín
- Cerca del lago
- En la montaña
- Zona tranquila/alejada
- Sin preferencia

---

### 7. Tu email
**Tipo:** Respuesta corta
**Obligatorio:** Sí
**Validación:** Debe ser un email válido
**Ayuda:** Te enviaremos las recomendaciones a este email

---

### 8. Tu nombre
**Tipo:** Respuesta corta
**Obligatorio:** Sí
**Ayuda:** ¿Cómo te llamamos?

---

### 9. Tu teléfono (opcional)
**Tipo:** Respuesta corta
**Obligatorio:** No
**Ayuda:** Por si necesitamos contactarte rápidamente (WhatsApp preferido)

---

### 10. ¿Algo más que quieras contarnos?
**Tipo:** Párrafo
**Obligatorio:** No
**Ayuda:** Cualquier información adicional que nos ayude a encontrar tu cabaña ideal

---

## Configuración de Google Forms

### Ajustes generales:
- ✅ Recopilar direcciones de email
- ✅ Limitar a 1 respuesta
- ✅ Mostrar barra de progreso
- ✅ Orden aleatorio de preguntas: NO

### Mensaje de confirmación:
```
¡Gracias por tu consulta! 🏔️

Estamos procesando tu solicitud y pronto te enviaremos recomendaciones
personalizadas de cabañas que se ajusten a tus necesidades.

Revisaremos tu email en las próximas 24-48 horas.

¡Que disfrutes tu viaje a San Martín de los Andes!
```

### Notificaciones:
- ✅ Activar notificaciones por email al recibir respuestas
- ✅ Conectar con Google Sheets para registro automático

---

## Integración con Google Sheets

### Columnas automáticas:
- Timestamp (fecha/hora de respuesta)
- Email
- Nombre
- Teléfono
- Fecha de llegada
- Fecha de salida
- Cantidad de personas
- Presupuesto
- Servicios deseados
- Preferencia de ubicación
- Comentarios adicionales

### Columnas adicionales a agregar manualmente:
- **Estado** (Nuevo / Contactado / Enviado a cabañas / Cerrado)
- **Cabañas contactadas** (lista de cabañas que recibieron el lead)
- **Respuestas recibidas** (cuántas cabañas respondieron)
- **Notas internas**

---

## Próximos pasos después de recibir un lead

1. ✅ Validar que el lead sea de calidad (fechas futuras, presupuesto realista)
2. ✅ Buscar 3-5 cabañas que coincidan con los criterios
3. ✅ Contactar a las cabañas por WhatsApp/email
4. ✅ Enviar la consulta del turista
5. ✅ Registrar quién respondió
6. ✅ Si hay interés, enviar contacto de la cabaña al turista

---

## Métricas a trackear

- **Tasa de completado del formulario** (visitantes vs respuestas)
- **Calidad de leads** (% de leads válidos)
- **Tiempo de respuesta** (cuánto tardamos en contactar cabañas)
- **Conversión** (leads que resultaron en reserva)

---

**Última actualización:** Marzo 2026
