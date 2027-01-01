//! Analizador fisicoquímico de secuencias de aminoácidos (notación IUPAC de 1 letra).
//! Solo para uso en laboratorio e investigación. No es consejo médico.

#[derive(Debug, Clone, PartialEq)]
pub struct AnalisisSecuencia {
    pub longitud: usize,
    pub masa_promedio_da: f64,
    pub masa_monoisotopica_da: f64,
    pub carga_neta_ph7: f64,
    pub punto_isoelectrico: f64,
    pub gravy: f64,
    pub extincion_280: u32,
}

fn datos_residuo(c: char) -> Option<(f64, f64, f64)> {
    match c {
        'A' => Some((71.0788, 71.03711, 1.8)),
        'R' => Some((156.1875, 156.10111, -4.5)),
        'N' => Some((114.1038, 114.04293, -3.5)),
        'D' => Some((115.0886, 115.02694, -3.5)),
        'C' => Some((103.1388, 103.00919, 2.5)),
        'E' => Some((129.1155, 129.04259, -3.5)),
        'Q' => Some((128.1307, 128.05858, -3.5)),
        'G' => Some((57.0519, 57.02146, -0.4)),
        'H' => Some((137.1411, 137.05891, -3.2)),
        'I' => Some((113.1594, 113.08406, 4.5)),
        'L' => Some((113.1594, 113.08406, 3.8)),
        'K' => Some((128.1741, 128.09496, -3.9)),
        'M' => Some((131.1926, 131.04049, 1.9)),
        'F' => Some((147.1766, 147.06841, 2.8)),
        'P' => Some((97.1167, 97.05276, -1.6)),
        'S' => Some((87.0782, 87.03203, -0.8)),
        'T' => Some((101.1051, 101.04768, -0.7)),
        'W' => Some((186.2132, 186.07931, -0.9)),
        'Y' => Some((163.1760, 163.06333, -1.3)),
        'V' => Some((99.1326, 99.06841, 4.2)),
        _ => None,
    }
}

fn carga_a_ph(seq: &[char], ph: f64) -> f64 {
    let mut pos = 1.0 / (1.0 + 10_f64.powf(ph - 9.69));
    let mut neg = 1.0 / (1.0 + 10_f64.powf(2.34 - ph));
    for &c in seq {
        match c {
            'K' => pos += 1.0 / (1.0 + 10_f64.powf(ph - 10.54)),
            'R' => pos += 1.0 / (1.0 + 10_f64.powf(ph - 12.48)),
            'H' => pos += 1.0 / (1.0 + 10_f64.powf(ph - 6.04)),
            'D' => neg += 1.0 / (1.0 + 10_f64.powf(3.90 - ph)),
            'E' => neg += 1.0 / (1.0 + 10_f64.powf(4.07 - ph)),
            'C' => neg += 1.0 / (1.0 + 10_f64.powf(8.37 - ph)),
            'Y' => neg += 1.0 / (1.0 + 10_f64.powf(10.46 - ph)),
            _ => {}
        }
    }
    pos - neg
}

fn round2(v: f64) -> f64 { (v * 100.0).round() / 100.0 }

pub fn analizar_secuencia(secuencia: &str) -> Result<AnalisisSecuencia, String> {
    let chars: Vec<char> = secuencia.trim().to_uppercase().chars().filter(|c| !c.is_whitespace() && *c != '-').collect();
    if chars.is_empty() { return Err("La secuencia está vacía.".to_string()); }
    let (mut mp, mut mm, mut kd, mut ext, mut cys) = (18.01528_f64, 18.01056_f64, 0.0_f64, 0_u32, 0_u32);
    for &c in &chars {
        let (p, m, k) = datos_residuo(c).ok_or_else(|| format!("Residuo no estándar: {}", c))?;
        mp += p; mm += m; kd += k;
        if c == 'W' { ext += 5500; }
        if c == 'Y' { ext += 1490; }
        if c == 'C' { cys += 1; }
    }
    ext += (cys / 2) * 125;
    let (mut lo, mut hi) = (0.0_f64, 14.0_f64);
    for _ in 0..40 {
        let mid = (lo + hi) / 2.0;
        if carga_a_ph(&chars, mid) > 0.0 { lo = mid; } else { hi = mid; }
    }
    Ok(AnalisisSecuencia {
        longitud: chars.len(),
        masa_promedio_da: round2(mp),
        masa_monoisotopica_da: round2(mm),
        carga_neta_ph7: round2(carga_a_ph(&chars, 7.0)),
        punto_isoelectrico: round2((lo + hi) / 2.0),
        gravy: round2(kd / (chars.len() as f64)),
        extincion_280: ext,
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn prueba_ghk() {
        let r = analizar_secuencia("GHK").unwrap();
        assert_eq!(r.longitud, 3);
        assert!((r.masa_promedio_da - 340.38).abs() < 0.1);
        assert!(r.carga_neta_ph7 > 0.5);
    }
    #[test]
    fn prueba_invalida() { assert!(analizar_secuencia("XYZ").is_err()); }
}
