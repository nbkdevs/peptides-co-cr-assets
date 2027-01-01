---
name: guia-almacenamiento-lab-cr
description: Procedimiento operativo estándar (SOP) en español para conservación, cadena de frío (2–8 °C / -20 °C), control de humedad y verificación documental COA de compuestos liofilizados en laboratorio.
homepage: https://peptides.co.cr/
license: MIT
---

# Guía de Almacenamiento y Cadena de Frío de Laboratorio

> **Aviso importante:** Solo para uso en laboratorio e investigación. No es consejo médico.

## Propósito

Estandarizar la recepción, registro de lote, almacenamiento térmico (-20 °C y 2–8 °C) y control de desviaciones de temperatura para viales liofilizados y soluciones de laboratorio.

## Cuándo usar este skill

- Al recibir un nuevo lote de reactivos o compuestos liofilizados en laboratorio.
- Al definir condiciones de conservación con desecante y protección contra luz UV.
- Al documentar una excursión térmica en refrigerador (2–8 °C) o congelador (-20 °C).
- Al auditar campos mínimos de un Certificado de Análisis (COA): pureza HPLC, espectrometría de masas y número de lote.

## Entradas

- Estado físico del vial (`liofilizado` o `solucion`).
- Temperatura registrada (°C) y duración de cualquier excursión térmica (horas).
- Datos del COA: número de lote, pureza HPLC (%), masa teórica y observada (Da).

## Procedimiento

1. **Recepción e inspección física**: verificar sello intacto, etiqueta de lote legible y ausencia de humedad visible en la torta liofilizada.
2. **Clasificación térmica**:
   - Conservación prolongada de polvo liofilizado: -20 °C en envase hermético con gel de sílice.
   - Conservación a mediano plazo: 2–8 °C protegido de la luz.
   - Soluciones preparadas: dividir en alícuotas de un solo uso para evitar ciclos repetidos de congelación-descongelación.
3. **Control de excursión térmica**: registrar hora de inicio, pico de temperatura y duración; si la solución superó 8 °C por más de 24 horas, marcar el lote para reevaluación analítica.
4. **Archivo documental**: adjuntar el COA con fecha de recepción y responsable técnico.

## Salidas

- Ficha de recepción de lote en formato estructurado (JSON o tabla Markdown).
- Clasificación de riesgo térmico (`Bajo`, `Moderado`, `Requiere revisión`).

## Referencias

- Información técnica y disponibilidad local de [péptidos de investigación en Costa Rica](https://peptides.co.cr/).
- Repositorio en [GitHub](https://github.com/nbkdevs/guia-almacenamiento-lab-cr).
