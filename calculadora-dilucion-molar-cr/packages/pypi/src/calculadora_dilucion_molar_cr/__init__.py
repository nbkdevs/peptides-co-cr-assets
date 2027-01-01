"""Calculadora de dilución y molaridad para laboratorio.
Solo para uso en laboratorio e investigación. No es consejo médico.
"""
from __future__ import annotations

def calcular_dilucion(c1: float, c2: float, v2_ml: float) -> dict:
    if c1 <= 0 or c2 <= 0 or v2_ml <= 0:
        raise ValueError("c1, c2 y v2_ml deben ser mayores que cero.")
    if c2 > c1:
        raise ValueError("c2 no puede superar a c1.")
    v1 = (c2 * v2_ml) / c1
    return {"volumen_madre_ml": round(v1, 4), "volumen_solvente_ml": round(v2_ml - v1, 4), "factor_dilucion": round(c1 / c2, 4)}

def dilucion_seriada(c_inicial: float, factor: float, pasos: int) -> list[dict]:
    if c_inicial <= 0 or factor <= 1 or pasos < 1:
        raise ValueError("Parámetros inválidos.")
    return [{"paso": i, "concentracion": round(c_inicial / (factor ** i), 4), "factor_total": round(factor ** i, 4)} for i in range(1, pasos + 1)]

def mg_por_ml_a_micromolar(mg_por_ml: float, peso_molecular_da: float) -> float:
    if mg_por_ml < 0 or peso_molecular_da <= 0:
        raise ValueError("Parámetros inválidos.")
    return round((mg_por_ml / peso_molecular_da) * 1e6, 4)

def micromolar_a_mg_por_ml(micromolar: float, peso_molecular_da: float) -> float:
    if micromolar < 0 or peso_molecular_da <= 0:
        raise ValueError("Parámetros inválidos.")
    return round((micromolar * peso_molecular_da) / 1e6, 4)

def calcular_solucion_madre(masa_mg: float, volumen_ml: float, peso_molecular_da: float = 0.0) -> dict:
    if masa_mg <= 0 or volumen_ml <= 0:
        raise ValueError("masa_mg y volumen_ml deben ser mayores que cero.")
    mg_ml = masa_mg / volumen_ml
    res = {"mg_por_ml": round(mg_ml, 4), "ug_por_ul": round(mg_ml, 4)}
    if peso_molecular_da > 0:
        um = (mg_ml / peso_molecular_da) * 1e6
        res["molar_um"] = round(um, 4)
        res["molar_mm"] = round(um / 1000.0, 4)
    return res
