package dilucion

import "testing"

func TestCalcularDilucion(t *testing.T) {
	r, err := CalcularDilucion(10, 2, 5)
	if err != nil || r.VolumenMadreML != 1 || r.VolumenSolventeML != 4 || r.FactorDilucion != 5 {
		t.Fatalf("resultado inesperado: %+v (%v)", r, err)
	}
}

func TestMolaridad(t *testing.T) {
	um, err := MgPorMLAMicromolar(1.0, 1000.0)
	if err != nil || um != 1000 {
		t.Fatalf("esperado 1000, obtenido %v (%v)", um, err)
	}
	mg, err := MicromolarAMgPorML(1000.0, 1000.0)
	if err != nil || mg != 1.0 {
		t.Fatalf("esperado 1.0, obtenido %v (%v)", mg, err)
	}
}

func TestDilucionSeriada(t *testing.T) {
	pasos, err := DilucionSeriada(100, 2, 3)
	if err != nil || len(pasos) != 3 || pasos[2].Concentracion != 12.5 {
		t.Fatalf("serie inesperada: %+v (%v)", pasos, err)
	}
}
