import assert from "node:assert/strict";
import { calcularDilucion, dilucionSeriada, mgPorMlAMicromolar, micromolarAMgPorMl, calcularSolucionMadre } from "./index.js";
assert.equal(calcularDilucion(10, 2, 5).volumenMadreMl, 1);
assert.equal(dilucionSeriada(100, 2, 3)[2].concentracion, 12.5);
assert.equal(mgPorMlAMicromolar(1, 1000), 1000);
assert.equal(micromolarAMgPorMl(1000, 1000), 1);
assert.equal(calcularSolucionMadre(5, 2, 1000).molarMm, 2.5);
console.log("npm tests OK");
