/**
 * Calculadora de dilución y molaridad para laboratorio.
 * Solo para uso en laboratorio e investigación. No es consejo médico.
 */
const round4 = (n) => Math.round(n * 10000) / 10000;

export function calcularDilucion(c1, c2, v2Ml) {
  if (!(c1 > 0 && c2 > 0 && v2Ml > 0)) throw new RangeError("c1, c2 y v2Ml deben ser positivos.");
  if (c2 > c1) throw new RangeError("c2 no puede superar c1.");
  const volumenMadreMl = (c2 * v2Ml) / c1;
  return { volumenMadreMl: round4(volumenMadreMl), volumenSolventeMl: round4(v2Ml - volumenMadreMl), factorDilucion: round4(c1 / c2) };
}

export function dilucionSeriada(cInicial, factor, pasos) {
  if (!(cInicial > 0 && factor > 1 && Number.isInteger(pasos) && pasos >= 1)) throw new RangeError("Parámetros inválidos.");
  const out = [];
  for (let i = 1; i <= pasos; i++) {
    const factorTotal = Math.pow(factor, i);
    out.push({ paso: i, concentracion: round4(cInicial / factorTotal), factorTotal: round4(factorTotal) });
  }
  return out;
}

export function mgPorMlAMicromolar(mgPorMl, pesoMolecularDa) {
  if (!(mgPorMl >= 0 && pesoMolecularDa > 0)) throw new RangeError("Parámetros inválidos.");
  return round4((mgPorMl / pesoMolecularDa) * 1e6);
}

export function micromolarAMgPorMl(micromolar, pesoMolecularDa) {
  if (!(micromolar >= 0 && pesoMolecularDa > 0)) throw new RangeError("Parámetros inválidos.");
  return round4((micromolar * pesoMolecularDa) / 1e6);
}

export function calcularSolucionMadre(masaMg, volumenMl, pesoMolecularDa = 0) {
  if (!(masaMg > 0 && volumenMl > 0)) throw new RangeError("masaMg y volumenMl deben ser positivos.");
  const mgPorMl = masaMg / volumenMl;
  const res = { mgPorMl: round4(mgPorMl), ugPorUl: round4(mgPorMl) };
  if (pesoMolecularDa > 0) {
    const molarUm = (mgPorMl / pesoMolecularDa) * 1e6;
    res.molarUm = round4(molarUm);
    res.molarMm = round4(molarUm / 1000);
  }
  return res;
}
