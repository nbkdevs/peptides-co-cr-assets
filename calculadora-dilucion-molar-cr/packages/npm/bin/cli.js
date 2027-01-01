#!/usr/bin/env node
import { calcularDilucion, calcularSolucionMadre } from "../index.js";
const [cmd, a, b, c] = process.argv.slice(2);
if (cmd === "dilucion") console.log(JSON.stringify(calcularDilucion(Number(a), Number(b), Number(c)), null, 2));
else if (cmd === "madre") console.log(JSON.stringify(calcularSolucionMadre(Number(a), Number(b), Number(c || 0)), null, 2));
else console.log("Uso: dilucion-molar-cr dilucion <c1> <c2> <v2_ml> | madre <masa_mg> <vol_ml> [mw_da]");
