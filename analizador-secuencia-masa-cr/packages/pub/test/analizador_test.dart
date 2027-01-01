import 'package:test/test.dart';
import 'package:analizador_secuencia_masa_cr/analizador_secuencia_masa_cr.dart';
void main() {
  test('Analiza secuencia GHK', () {
    final r = analizarSecuencia('GHK');
    expect(r.longitud, equals(3));
    expect(r.masaPromedioDa, closeTo(340.38, 0.1));
    expect(r.cargaNetaPh7, greaterThan(0.5));
  });
}
