#!/usr/bin/env python3
"""Puerta de datos sucios inesIA: vetar una tabla antes de resumirla.

Idea adaptada el 2026-12-30 de data-analytics (openai/plugins, licencia
propietaria: solo la idea, código propio). Solo biblioteca estándar,
coste 0 €, en local. Comprueba duplicados exactos y de clave, nulos y
centinelas por columna con denominador, fechas futuras, atípicos por
MAD y reconciliación de una suma declarada. Veredicto: listo /
con_salvedades / necesita_revision.
"""
import argparse
import csv
import json
import statistics
import sys
from collections import Counter
from datetime import date
from pathlib import Path

CENTINELAS = {"", "unknown", "n/a", "na", "null", "none", "-", "0", "-1"}


def _numero(valor):
    try:
        return float(str(valor).replace(",", "."))
    except (TypeError, ValueError):
        return None


def vetar(ruta, clave=None, columna_fecha=None, columna_suma=None,
          suma_declarada=None, hoy=None):
    hoy = hoy or date.today()
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        filas = list(csv.DictReader(f))
    n = len(filas)
    columnas = list(filas[0]) if filas else []
    hallazgos = []

    def anota(regla, severidad, evidencia):
        hallazgos.append({"regla": regla, "severidad": severidad,
                          "evidencia": evidencia})

    if n == 0:
        return {"veredicto": "necesita_revision", "filas": 0,
                "hallazgos": [{"regla": "tabla_vacia", "severidad": "alta",
                               "evidencia": "0 filas"}], "gasto_eur": 0}

    exactas = Counter(tuple((f[c] or "").strip().lower() for c in columnas)
                      for f in filas)
    dup = sum(v - 1 for v in exactas.values() if v > 1)
    if dup:
        anota("filas_duplicadas", "alta", f"{dup}/{n} filas repetidas")

    if clave:
        claves = Counter((f[clave] or "").strip().lower() for f in filas)
        dup_clave = {k: v for k, v in claves.items() if v > 1 and k}
        vacias = claves.get("", 0)
        if dup_clave:
            anota("clave_duplicada", "alta",
                  f"{len(dup_clave)} claves repetidas de {len(claves)} "
                  f"({sum(dup_clave.values())}/{n} filas)")
        if vacias:
            anota("clave_vacia", "alta", f"{vacias}/{n} filas sin clave")

    for col in columnas:
        malos = sum(1 for f in filas
                    if (f[col] or "").strip().lower() in CENTINELAS)
        if malos:
            sev = "alta" if malos / n > 0.2 else "media"
            anota("nulos_o_centinelas", sev,
                  f"{col}: {malos}/{n} ({100 * malos / n:.1f} %)")

    if columna_fecha:
        futuras = 0
        for f in filas:
            try:
                if date.fromisoformat((f[columna_fecha] or "").strip()) > hoy:
                    futuras += 1
            except ValueError:
                pass
        if futuras:
            anota("fechas_futuras", "media", f"{futuras}/{n} filas")

    for col in columnas:
        nums = [v for v in (_numero(f[col]) for f in filas) if v is not None]
        if len(nums) >= 8 and len(nums) == n:
            med = statistics.median(nums)
            mad = statistics.median([abs(v - med) for v in nums])
            if mad > 0:
                atipicos = [v for v in nums if abs(v - med) > 6 * mad]
                if atipicos:
                    anota("atipicos_mad", "media",
                          f"{col}: {len(atipicos)}/{n} fuera de 6*MAD "
                          f"(mediana {med:g})")

    if columna_suma and suma_declarada is not None:
        suma = sum(v for v in (_numero(f[columna_suma]) for f in filas)
                   if v is not None)
        if abs(suma - suma_declarada) > 0.01:
            anota("suma_no_reconcilia", "alta",
                  f"{columna_suma} suma {suma:g}, declarado "
                  f"{suma_declarada:g}, diferencia {suma - suma_declarada:g}")

    if any(h["severidad"] == "alta" for h in hallazgos):
        veredicto = "necesita_revision"
    elif hallazgos:
        veredicto = "con_salvedades"
    else:
        veredicto = "listo"
    return {"veredicto": veredicto, "filas": n, "columnas": columnas,
            "hallazgos": hallazgos, "gasto_eur": 0}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv")
    ap.add_argument("--clave")
    ap.add_argument("--columna-fecha")
    ap.add_argument("--columna-suma")
    ap.add_argument("--suma-declarada", type=float)
    args = ap.parse_args()
    if not Path(args.csv).is_file():
        print(json.dumps({"veredicto": "necesita_revision",
                          "motivo": f"no existe {args.csv}"},
                         ensure_ascii=False))
        sys.exit(2)
    informe = vetar(args.csv, args.clave, args.columna_fecha,
                    args.columna_suma, args.suma_declarada)
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    sys.exit(0 if informe["veredicto"] == "listo" else 1)


if __name__ == "__main__":
    main()
