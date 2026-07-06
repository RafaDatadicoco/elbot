# Roadmap del Proyecto — Datadicoco
**Cliente único · Plataforma unificada · Mayo – Junio 2026**

---

## Semana 1 — 26–30 de mayo (arranque inmediato)

### [1] Activar chatbot actual — cambio de número
- **Responsable:** Luiz
- **Descripción:** Actualizar el número de teléfono configurado y poner el bot en producción. Evaluar envío automático de resumen por email (a confirmar con Daniel).
- **Dependencias:** Ninguna — quick win inmediato.

### [2a] Acceso a UChat + auditoría del bot a migrar
- **Responsable:** Daniel (acceso) → Luiz (auditoría)
- **Descripción:** Daniel proporciona acceso a UChat. Luiz revisa flujos, integraciones y funcionalidades del bot existente antes de replicarlo.
- **Dependencias:** Ninguna. **Bloquea el punto 2b.**

### [5a] Inicio de migración al servidor de Datadicoco *(en paralelo)*
- **Responsable:** Luiz + Rafa — 50/50
- **Descripción:** Crear repositorio GitHub bajo la cuenta de Datadicoco. Configurar proyecto en Render (o servidor propio). Transferir ownership del código.

---

## Semana 2 — 2–6 de junio

### [2b] Migrar bot de UChat a la plataforma propia
- **Responsable:** Luiz — 100%
- **Descripción:** Replicar el bot auditado: flujos, respuestas, integraciones y conexiones.
- **Dependencias:** Depende de [2a].

### [3a] Datadicoco prepara el flujo del nuevo bot genérico
- **Responsable:** Daniel + equipo
- **Descripción:** Diseñar el nuevo flujo (similar al existente pero más genérico). Luiz no interviene en esta etapa.
- **Dependencias:** Ninguna. **Bloquea el punto 3b.**

### [4a] Diseño de la integración callbot + transcripciones *(en paralelo)*
- **Responsable:** Rafa + Luiz
- **Descripción:** Alinear arquitectura para mostrar callbots y transcripciones en el panel. Definir estructura de datos y endpoints.

---

## Semana 3 — 9–13 de junio

### [3b] Conectar e integrar el nuevo bot genérico
- **Responsable:** Luiz — integraciones técnicas
- **Descripción:** Con el flujo entregado por Datadicoco, Luiz realiza todas las conexiones con la plataforma. Testing y validación del comportamiento.
- **Dependencias:** Depende de [3a].

### [4b] Implementar vista de callbots y transcripciones
- **Responsable:** Rafa + Luiz
- **Descripción:** Desarrollo de la sección de callbots en el dashboard: historial de llamadas, transcripciones por sesión, filtros básicos.
- **Dependencias:** Depende de [4a].

### [5b] Mejoras de plataforma — iteración 1 *(en paralelo)*
- **Responsable:** Luiz + Rafa — 50/50
- **Descripción:** UX, rendimiento, gestión de permisos por cliente. Priorizar según backlog definido con Daniel.

---

## Semana 4 — 16–20 de junio

### [✓] QA integral + demo al cliente
- **Responsable:** Daniel (presenta) · Luiz (soporte técnico)
- **Descripción:** Prueba end-to-end de los 4 bots, panel unificado y transcripciones. Demo interna y presentación al cliente con todo centralizado.
- **Dependencias:** Depende de [2b], [3b], [4b].

### [5c] Plataforma 100% en servidor Datadicoco
- **Responsable:** Luiz + Rafa
- **Descripción:** Cortar acceso a la plataforma original. Confirmar que todos los bots y datos están en la infraestructura de Datadicoco.
- **Dependencias:** Depende de [5a] + [5b].

---

## Puntos abiertos

- **Email automático:** pendiente de confirmación por parte de Daniel (¿entra en Semana 1 o se pospone?).
- **Facturación:** emitir factura de €500 por plataforma en Semana 1 · 50% del mantenimiento mensual del cliente (~€90/mes) a partir de la entrega final.

---

*Roadmap generado el 25/05/2026 con base en los próximos pasos enviados por Daniel (Datadicoco).*
