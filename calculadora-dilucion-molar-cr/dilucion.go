// Package dilucion ofrece cálculos de dilución y molaridad para laboratorio.
// Solo para uso en laboratorio e investigación. No es consejo médico.
package dilucion

import (
	"errors"
	"math"
)

type ResultadoDilucion struct {
	VolumenMadreML    float64
	VolumenSolventeML float64
	FactorDilucion    float64
}

type PasoSeriado struct {
	Paso          int
	Concentracion float64
	FactorTotal   float64
}

type SolucionMadre struct {
	MgPorML float64
	UgPorUL float64
	MolarMM float64
	MolarUM float64
}

func round4(v float64) float64 {
	return math.Round(v*10000) / 10000
}

func CalcularDilucion(c1, c2, v2ML float64) (ResultadoDilucion, error) {
	if c1 <= 0 || c2 <= 0 || v2ML <= 0 {
		return ResultadoDilucion{}, errors.New("c1, c2 y v2 deben ser mayores que cero")
	}
	if c2 > c1 {
		return ResultadoDilucion{}, errors.New("c2 no puede superar a c1")
	}
	v1 := (c2 * v2ML) / c1
	return ResultadoDilucion{
		VolumenMadreML:    round4(v1),
		VolumenSolventeML: round4(v2ML - v1),
		FactorDilucion:    round4(c1 / c2),
	}, nil
}

func DilucionSeriada(cInicial, factor float64, pasos int) ([]PasoSeriado, error) {
	if cInicial <= 0 || factor <= 1 || pasos < 1 {
		return nil, errors.New("parámetros inválidos")
	}
	res := make([]PasoSeriado, 0, pasos)
	for i := 1; i <= pasos; i++ {
		ft := math.Pow(factor, float64(i))
		res = append(res, PasoSeriado{
			Paso:          i,
			Concentracion: round4(cInicial / ft),
			FactorTotal:   round4(ft),
		})
	}
	return res, nil
}

func MgPorMLAMicromolar(mgPorML, pesoMolecularDa float64) (float64, error) {
	if mgPorML < 0 || pesoMolecularDa <= 0 {
		return 0, errors.New("parámetros inválidos")
	}
	return round4((mgPorML / pesoMolecularDa) * 1e6), nil
}

func MicromolarAMgPorML(micromolar, pesoMolecularDa float64) (float64, error) {
	if micromolar < 0 || pesoMolecularDa <= 0 {
		return 0, errors.New("parámetros inválidos")
	}
	return round4((micromolar * pesoMolecularDa) / 1e6), nil
}

func CalcularSolucionMadre(masaMg, volumenML, pesoMolecularDa float64) (SolucionMadre, error) {
	if masaMg <= 0 || volumenML <= 0 {
		return SolucionMadre{}, errors.New("masaMg y volumenML deben ser positivos")
	}
	mgML := masaMg / volumenML
	out := SolucionMadre{MgPorML: round4(mgML), UgPorUL: round4(mgML)}
	if pesoMolecularDa > 0 {
		um := (mgML / pesoMolecularDa) * 1e6
		out.MolarUM = round4(um)
		out.MolarMM = round4(um / 1000.0)
	}
	return out, nil
}
