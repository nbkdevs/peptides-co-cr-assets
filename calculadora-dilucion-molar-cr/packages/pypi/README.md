# calculadora-dilucion-molar-cr

Biblioteca y CLI en Python para cálculos de dilución (C1*V1 = C2*V2), diluciones seriadas y conversión entre mg/mL y molaridad (µM / mM) en laboratorio.

> **Aviso:** Solo para uso en laboratorio e investigación. No es consejo médico.

## Uso rápido

```python
from calculadora_dilucion_molar_cr import calcular_dilucion, calcular_solucion_madre
print(calcular_dilucion(10.0, 2.0, 5.0))
print(calcular_solucion_madre(5.0, 2.0, peso_molecular_da=1500.0))
```

## Enlaces

- [péptidos de investigación en Costa Rica](https://peptides.co.cr/)
- [Repositorio en GitHub](https://github.com/nbkdevs/calculadora-dilucion-molar-cr)
- [Planificador de Estabilidad de Viales](https://huggingface.co/spaces/iamnazzal/planificador-estabilidad-vial-cr)
