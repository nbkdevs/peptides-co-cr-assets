import argparse, json
from . import calcular_dilucion, calcular_solucion_madre

def main():
    p = argparse.ArgumentParser(description="Calculadora de dilución y molaridad de laboratorio.")
    sub = p.add_subparsers(dest="cmd")
    d = sub.add_parser("dilucion")
    d.add_argument("c1", type=float); d.add_argument("c2", type=float); d.add_argument("v2_ml", type=float)
    m = sub.add_parser("madre")
    m.add_argument("masa_mg", type=float); m.add_argument("vol_ml", type=float); m.add_argument("--mw", type=float, default=0.0)
    args = p.parse_args()
    if args.cmd == "dilucion": print(json.dumps(calcular_dilucion(args.c1, args.c2, args.v2_ml), indent=2))
    elif args.cmd == "madre": print(json.dumps(calcular_solucion_madre(args.masa_mg, args.vol_ml, args.mw), indent=2))
    else: p.print_help()
