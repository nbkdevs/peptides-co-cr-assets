/// Analizador fisicoquímico de secuencias de aminoácidos en notación de 1 letra.
/// Solo para uso en laboratorio e investigación. No es consejo médico.
library;

import 'dart:math' as math;

class AnalisisSecuencia {
  final int longitud;
  final double masaPromedioDa;
  final double masaMonoisotopicaDa;
  final double cargaNetaPh7;
  final double puntoIsoelectrico;
  final double gravy;
  final int extincion280;

  const AnalisisSecuencia({
    required this.longitud,
    required this.masaPromedioDa,
    required this.masaMonoisotopicaDa,
    required this.cargaNetaPh7,
    required this.puntoIsoelectrico,
    required this.gravy,
    required this.extincion280,
  });
}

const Map<String, List<double>> _residuos = {
  'A': [71.0788, 71.03711, 1.8], 'R': [156.1875, 156.10111, -4.5],
  'N': [114.1038, 114.04293, -3.5], 'D': [115.0886, 115.02694, -3.5],
  'C': [103.1388, 103.00919, 2.5], 'E': [129.1155, 129.04259, -3.5],
  'Q': [128.1307, 128.05858, -3.5], 'G': [57.0519, 57.02146, -0.4],
  'H': [137.1411, 137.05891, -3.2], 'I': [113.1594, 113.08406, 4.5],
  'L': [113.1594, 113.08406, 3.8], 'K': [128.1741, 128.09496, -3.9],
  'M': [131.1926, 131.04049, 1.9], 'F': [147.1766, 147.06841, 2.8],
  'P': [97.1167, 97.05276, -1.6], 'S': [87.0782, 87.03203, -0.8],
  'T': [101.1051, 101.04768, -0.7], 'W': [186.2132, 186.07931, -0.9],
  'Y': [163.1760, 163.06333, -1.3], 'V': [99.1326, 99.06841, 4.2],
};

double _cargaAPh(List<String> seq, double ph) {
  double pos = 1.0 / (1.0 + math.pow(10, ph - 9.69));
  double neg = 1.0 / (1.0 + math.pow(10, 2.34 - ph));
  for (final c in seq) {
    if (c == 'K') pos += 1.0 / (1.0 + math.pow(10, ph - 10.54));
    if (c == 'R') pos += 1.0 / (1.0 + math.pow(10, ph - 12.48));
    if (c == 'H') pos += 1.0 / (1.0 + math.pow(10, ph - 6.04));
    if (c == 'D') neg += 1.0 / (1.0 + math.pow(10, 3.90 - ph));
    if (c == 'E') neg += 1.0 / (1.0 + math.pow(10, 4.07 - ph));
    if (c == 'C') neg += 1.0 / (1.0 + math.pow(10, 8.37 - ph));
    if (c == 'Y') neg += 1.0 / (1.0 + math.pow(10, 10.46 - ph));
  }
  return pos - neg;
}

double _r2(double v) => (v * 100).roundToDouble() / 100;

AnalisisSecuencia analizarSecuencia(String secuencia) {
  final limpia = secuencia.trim().toUpperCase().replaceAll(RegExp(r'[\s-]+'), '');
  if (limpia.isEmpty) throw ArgumentError('La secuencia está vacía.');
  final chars = limpia.split('');
  double mp = 18.01528, mm = 18.01056, kd = 0.0;
  int ext = 0, cys = 0;
  for (final c in chars) {
    final d = _residuos[c];
    if (d == null) throw ArgumentError('Residuo no estándar: $c');
    mp += d[0]; mm += d[1]; kd += d[2];
    if (c == 'W') ext += 5500;
    if (c == 'Y') ext += 1490;
    if (c == 'C') cys += 1;
  }
  ext += (cys ~/ 2) * 125;
  double lo = 0.0, hi = 14.0;
  for (int i = 0; i < 40; i++) {
    final mid = (lo + hi) / 2.0;
    if (_cargaAPh(chars, mid) > 0) lo = mid; else hi = mid;
  }
  return AnalisisSecuencia(
    longitud: chars.length,
    masaPromedioDa: _r2(mp),
    masaMonoisotopicaDa: _r2(mm),
    cargaNetaPh7: _r2(_cargaAPh(chars, 7.0)),
    puntoIsoelectrico: _r2((lo + hi) / 2.0),
    gravy: _r2(kd / chars.length),
    extincion280: ext,
  );
}
