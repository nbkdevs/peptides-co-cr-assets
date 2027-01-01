# Calculadora de Dilución y Molaridad de Laboratorio

Cálculos de laboratorio en español para preparar soluciones y convertir concentraciones.

> **Aviso:** Solo para uso en laboratorio e investigación. No es consejo médico.

## Fórmulas

La cantidad de soluto se conserva: **C1 × V1 = C2 × V2**.

- C1: concentración inicial.
- C2: concentración deseada, que no puede superar C1.
- V2: volumen final.
- V1 = C2 × V2 / C1: volumen de solución madre.
- Volumen de solvente = V2 − V1, suponiendo volúmenes aditivos.

Para preparar 5 mL a 2 mg/mL desde una solución de 10 mg/mL, tome 1 mL de solución madre y añada 4 mL de solvente.

## Diluciones seriadas

Con un factor constante F, la concentración del paso n es **Cn = C0 / Fⁿ**. Por ejemplo, `dilucion_seriada(100, 2, 3)` devuelve 50, 25 y 12,5.

## Conversión de unidades

Con masa molecular en g/mol:

- **µM = mg/mL ÷ masa molecular × 1 000 000**
- **mg/mL = µM × masa molecular ÷ 1 000 000**
- 1 mg/mL = 1 µg/µL.

Instalación:

```bash
pip install calculadora-dilucion-molar-cr
npm install calculadora-dilucion-molar-cr
```

Ejemplo en Python:

```python
from calculadora_dilucion_molar_cr import calcular_dilucion, calcular_solucion_madre

print(calcular_dilucion(10.0, 2.0, 5.0))
print(calcular_solucion_madre(5.0, 2.0, peso_molecular_da=1500.0))
```

## Referencias

- [péptidos de investigación en Costa Rica](https://peptides.co.cr/)
- [Código fuente](https://github.com/nbkdevs/calculadora-dilucion-molar-cr)
