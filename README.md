# CRM Lead Rule Scoring 🎯

![Odoo Version](https://img.shields.io/badge/Odoo-18.0-purple?style=flat-square&logo=odoo)
![License](https://img.shields.io/badge/license-AGPL--3-blue?style=flat-square)
![Status](https://img.shields.io/badge/status-Stable-green?style=flat-square)

**Potencia tu equipo de ventas automatizando la calificación de leads.**

Este módulo para **Odoo 18 Community** permite definir reglas flexibles para puntuar tus leads y oportunidades automáticamente. Clasifica a tus prospectos, prioriza los más valiosos y dispara acciones automáticas para no perder ninguna oportunidad de venta.

---

## 🚀 ¿Cómo funciona?

El sistema evalúa cada Lead/Oportunidad basándose en reglas que tú defines. Si se cumplen las condiciones, se suma (o resta) puntaje. Dependiendo del puntaje total, el sistema puede ejecutar acciones automáticas.

```mermaid
graph TD
    A[Nuevo Lead / Cambio en Lead] --> B{Evaluar Reglas}
    B -->|Cumple Condición 1| C[+ Puntos]
    B -->|Cumple Condición 2| D[- Puntos]
    B -->|No cumple| E[Sin cambio]
    C --> F[Calcular Score Total]
    D --> F
    E --> F
    F --> G{Verificar Acciones}
    G -->|Score > Umbral Alto| H[Acción: Asignar a Experto]
    G -->|Score < Umbral Bajo| I[Acción: Enviar Email Nutrición]
    G -->|Rango Medio| J[Sin Acción Inmediata]
```

---

## ✨ Características Principales

*   **Reglas Flexibles**: Crea reglas basadas en cualquier campo (País, Industria, Origen, Etapa, etc.).
*   **Scoring Dinámico**: Cálculo automático al crear o modificar un lead.
*   **Segmentación**: Clasifica leads en **Bajo**, **Medio** o **Alto** valor.
*   **Automatización Potente**:
    *   👤 **Reasignación**: Mueve leads calientes a tus mejores vendedores.
    *   📅 **Actividades**: Programa llamadas o reuniones automáticamente.
    *   📧 **Emails**: Envía correos de bienvenida o nutrición basados en el score.
*   **Cron Job**: Recálculo periódico para mantener los scores actualizados con el paso del tiempo.

---

## 🛠️ Guía de Configuración

### 1. Definir Reglas de Scoring
Ve a `CRM > Configuración > Reglas de Score`.

| Regla | Condición | Puntos | Explicación |
| :--- | :--- | :--- | :--- |
| **País Objetivo** | País es `España` | **+10** | Priorizamos leads locales. |
| **Industria Clave** | Industria es `Tecnología` | **+20** | Nuestro sector objetivo. |
| **Datos Faltantes** | Teléfono `no está establecido` | **-15** | Lead difícil de contactar. |
| **Origen Web** | Fuente es `Sitio Web` | **+5** | Leads orgánicos. |

### 2. Configurar Acciones Automáticas
Ve a `CRM > Configuración > Acciones de Score`.

Define qué sucede cuando un lead alcanza cierto puntaje.

*   **Ejemplo "Lead Caliente"**:
    *   **Rango de Score**: Mayor a 50.
    *   **Acción**: Asignar al equipo "Ventas VIP" y crear actividad "Llamar Urgente".
*   **Ejemplo "Lead Frío"**:
    *   **Rango de Score**: Menor a 0.
    *   **Acción**: Enviar correo de "Gracias por su interés" y mover a etapa "Nutrición".

### 3. Automatización (Opcional)
Por defecto, el sistema recalcula scores periódicamente.
*   Puedes activar/pausar esto en `Ajustes > CRM > Lead Scoring por Reglas`.

---

## 💡 Casos de Uso Reales

### Escenario A: Filtrado de Spam y Calidad
> **Problema**: Llegan muchos leads sin teléfono o de países donde no vendemos.
> **Solución**:
> *   Regla: Si `País` no es [Tu País] -> **-100 puntos**.
> *   Regla: Si `Teléfono` está vacío -> **-20 puntos**.
> *   Acción: Si Score < -50 -> Mover a etapa "Perdido/Spam".

### Escenario B: Priorización de Grandes Cuentas
> **Problema**: Los vendedores pierden tiempo en leads pequeños y descuidan los grandes.
> **Solución**:
> *   Regla: Si `Ingreso Estimado` > 10.000€ -> **+50 puntos**.
> *   Acción: Si Score > 40 -> Asignar al "Gerente de Cuentas" y marcar como "Prioridad Alta".

---

## 📦 Instalación

1.  Clona este repositorio en tu carpeta de addons:
    ```bash
    git clone https://github.com/jualvara/odoo-crm-lead-rule-scoring.git
    ```
2.  Actualiza tu lista de aplicaciones en Odoo.
3.  Instala el módulo **CRM Lead Rule Scoring**.

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Si tienes ideas para mejorar el scoring o nuevas acciones, no dudes en abrir un *Pull Request* o reportar un *Issue*.

## 📄 Licencia

Este proyecto está bajo la licencia **AGPL-3**.

---
**Autor:** Juan Alvarado (juanalvara@ucm.es)
