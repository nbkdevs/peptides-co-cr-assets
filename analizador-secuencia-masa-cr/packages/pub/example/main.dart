import 'package:analizador_secuencia_masa_cr/analizador_secuencia_masa_cr.dart';
void main() {
  final r = analizarSecuencia('GHK');
  print('Masa promedio: ${r.masaPromedioDa} Da, pI: ${r.puntoIsoelectrico}');
}
