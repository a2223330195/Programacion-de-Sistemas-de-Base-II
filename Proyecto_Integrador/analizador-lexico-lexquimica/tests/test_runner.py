"""Suite automatizada de pruebas para LexQuimica 2.0.
Ejecuta todos los casos válidos, inválidos y ejemplos, verifica el resultado esperado
y guarda las salidas generadas en tests/outputs/ como archivos .txt.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "src")
OUT_DIR = os.path.join(ROOT, "tests", "outputs")

if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from main import run_pipeline


CASOS = [
    # (ruta_relativa, codigo_salida_esperado, etiqueta_fase_esperada_si_falla)
    ("tests/valid/quimica.txt", 0, None),
    ("tests/valid/compuestos_y_masas.txt", 0, None),
    ("tests/valid/funciones_recursivas.txt", 0, None),
    ("tests/valid/control_flujo.txt", 0, None),
    ("tests/valid/alcances_y_tipos.txt", 0, None),
    ("tests/valid/laboratorio_completo.txt", 0, None),
    ("examples/catalogo_compuestos.txt", 0, None),
    ("examples/calculo_estequiometrico.txt", 0, None),
    ("examples/clasificador_reactivos.txt", 0, None),
    ("tests/invalid/quimica2.txt", 1, "[LEXER]"),
    ("tests/invalid/quimica3.txt", 1, "[LEXER]"),
    ("tests/invalid/errores_sintacticos.txt", 1, "[PARSER]"),
    ("tests/invalid/errores_palabras_clave.txt", 1, "[PARSER]"),
    ("tests/invalid/errores_semanticos.txt", 1, "[SEMANTIC]"),
    ("tests/invalid/errores_tipos.txt", 1, "[SEMANTIC]"),
    ("tests/invalid/errores_quimicos.txt", 1, "[SEMANTIC]"),
    ("tests/invalid/errores_runtime.txt", 1, "[RUNTIME]"),
]


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    os.makedirs(OUT_DIR, exist_ok=True)
    aprobadas = 0
    fallidas = 0

    print("=" * 72)
    print("   SUITE DE PRUEBAS AUTOMATIZADAS - LEXQUIMICA 2.0")
    print("=" * 72)

    for rel_path, expected_code, expected_tag in CASOS:
        abs_path = os.path.join(ROOT, rel_path)
        os.chdir(ROOT)
        code, report = run_pipeline(rel_path, show_tokens=False, show_ast=False)

        # Guardar salida .txt en tests/outputs/
        out_name = rel_path.replace("/", "_").replace(".txt", "_out.txt")
        with open(os.path.join(OUT_DIR, out_name), "w", encoding="utf-8") as f:
            f.write(report + "\n")

        ok_code = (code == expected_code)
        ok_tag = (expected_tag is None) or (expected_tag in report)

        if ok_code and ok_tag:
            aprobadas += 1
            estado = "PASS"
        else:
            fallidas += 1
            estado = "FAIL"

        tipo = "VALIDO" if expected_code == 0 else f"INVALIDO {expected_tag}"
        print(f" [{estado}] {rel_path:<42} | Esperado: {tipo:<18} | Exit: {code}")

    print("-" * 72)
    print(f"Resumen: {aprobadas}/{len(CASOS)} pruebas aprobadas, {fallidas} fallidas.")
    print(f"Salidas .txt exportadas en: {os.path.relpath(OUT_DIR, ROOT)}")
    print("=" * 72)
    return 0 if fallidas == 0 else 1


if __name__ == "__main__":
    sys.exit(main())