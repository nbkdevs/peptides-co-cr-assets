# calculadora-dilucion-molar-cr

Biblioteca y CLI en Node.js para cálculos de laboratorio: diluciones C1*V1 = C2*V2, diluciones seriadas y conversión entre concentración másica (mg/mL) y molaridad (mM / µM).

> **Aviso:** Solo para uso en laboratorio e investigación. No es consejo médico.

## Uso rápido

```js
import { calcularDilucion, calcularSolucionMadre } from "calculadora-dilucion-molar-cr";
console.log(calcularDilucion(10, 2, 5));
console.log(calcularSolucionMadre(5, 2, 1419.5));
```

## Enlaces

- [péptidos de investigación en Costa Rica](https://peptides.co.cr/)
- [Repositorio en GitHub](https://github.com/nbkdevs/calculadora-dilucion-molar-cr)
- [Planificador de Estabilidad de Viales](https://huggingface.co/spaces/iamnazzal/planificador-estabilidad-vial-cr)
