"""Utilidades de dominio químico para LexQuimica (nomenclatura IUPAC, fórmulas y masa molar)."""
from dataclasses import dataclass
from math import gcd
from typing import Dict, List, Optional, Tuple


# Catálogo de elementos soportados por la gramática de LexQuimica
ELEMENTOS_QUIMICOS: Dict[str, dict] = {
    "hierro": {
        "simbolo": "Fe",
        "masa_atomica": 55.845,
        "es_metal": True,
        "prefijos_oxido": {"mono", "di", "tri"},
        "prefijos_hidroxido": {"di", "tri"},
        "prefijos_hidruro": {"di", "tri"},
    },
    "sodio": {
        "simbolo": "Na",
        "masa_atomica": 22.990,
        "es_metal": True,
        "prefijos_oxido": {"mono"},
        "prefijos_hidroxido": {"mono"},
        "prefijos_hidruro": {"mono"},
    },
    "calcio": {
        "simbolo": "Ca",
        "masa_atomica": 40.078,
        "es_metal": True,
        "prefijos_oxido": {"mono"},
        "prefijos_hidroxido": {"di"},
        "prefijos_hidruro": {"di"},
    },
    "magnesio": {
        "simbolo": "Mg",
        "masa_atomica": 24.305,
        "es_metal": True,
        "prefijos_oxido": {"mono"},
        "prefijos_hidroxido": {"di"},
        "prefijos_hidruro": {"di"},
    },
    "aluminio": {
        "simbolo": "Al",
        "masa_atomica": 26.982,
        "es_metal": True,
        "prefijos_oxido": {"tri"},
        "prefijos_hidroxido": {"tri"},
        "prefijos_hidruro": {"tri"},
    },
    "carbono": {
        "simbolo": "C",
        "masa_atomica": 12.011,
        "es_metal": False,
        "prefijos_oxido": {"mono", "di"},
        "prefijos_hidroxido": set(),
        "prefijos_hidruro": {"tetra"},
    },
    "cloro": {
        "simbolo": "Cl",
        "masa_atomica": 35.450,
        "es_metal": False,
        "prefijos_oxido": {"mono", "di", "tri", "tetra", "penta", "hexa", "hepta"},
        "prefijos_hidroxido": set(),
        "prefijos_hidruro": {"mono"},
    },
}

VALENCIAS_ELEMENTOS: Dict[str, Dict[str, Tuple[int, ...]]] = {
    "hierro": {"oxido": (2, 3), "hidroxido": (2, 3), "hidruro": (2, 3)},
    "sodio": {"oxido": (1,), "hidroxido": (1,), "hidruro": (1,)},
    "calcio": {"oxido": (2,), "hidroxido": (2,), "hidruro": (2,)},
    "magnesio": {"oxido": (2,), "hidroxido": (2,), "hidruro": (2,)},
    "aluminio": {"oxido": (3,), "hidroxido": (3,), "hidruro": (3,)},
    "carbono": {"oxido": (2, 4), "hidroxido": (), "hidruro": (4,)},
    "cloro": {"oxido": (1, 3, 5, 7), "hidroxido": (), "hidruro": (1,)},
}

PREFIJOS_NUMERICOS: Dict[Optional[str], int] = {
    None: 1,
    "mono": 1,
    "di": 2,
    "tri": 3,
    "tetra": 4,
    "penta": 5,
    "hexa": 6,
    "hepta": 7,
}

MASA_OXIGENO = 15.999
MASA_HIDROGENO = 1.008
MASA_OH = MASA_OXIGENO + MASA_HIDROGENO


def normalizar_funcion(funcion: str) -> str:
    f = funcion.lower().strip()
    if f in ("oxido", "óxido", "xido"):
        return "oxido"
    if f in ("hidroxido", "hidróxido"):
        return "hidroxido"
    if f == "hidruro":
        return "hidruro"
    return f


def validar_compuesto_quimico(
    prefijo_funcion: Optional[str],
    funcion: str,
    prefijo_elemento: Optional[str],
    elemento: str,
) -> List[str]:
    """Valida reglas semánticas químicas (tipo metal/no metal y valencias/prefijos)."""
    errores: List[str] = []
    elem = elemento.lower()
    func_norm = normalizar_funcion(funcion)
    pref_func = prefijo_funcion.lower() if prefijo_funcion else "mono"
    pref_elem = prefijo_elemento.lower() if prefijo_elemento else "mono"

    if elem not in ELEMENTOS_QUIMICOS:
        errores.append(f"Elemento químico desconocido '{elemento}'.")
        return errores

    info = ELEMENTOS_QUIMICOS[elem]

    # Regla 1: Los no metales no forman hidróxidos
    if func_norm == "hidroxido" and not info["es_metal"]:
        errores.append(
            f"El no metal '{elem}' no puede formar hidróxidos (requiere un elemento metálico)."
        )
        return errores

    # Regla 2: Validación de prefijos permitidos según la función química y valencias
    clave_prefijos = f"prefijos_{func_norm}"
    permitidos = info.get(clave_prefijos, set())
    if permitidos and pref_func not in permitidos:
        esperados = ", ".join(sorted(permitidos))
        errores.append(
            f"Valencia incompatible: '{elem}' no soporta el prefijo '{pref_func}' "
            f"en función '{func_norm}' (permitidos: {esperados})."
        )

    # Regla 3: En compuestos inorgánicos binarios simples, el subíndice del elemento no excede 'di'
    if pref_elem not in ("mono", "di"):
        errores.append(
            f"Subíndice de elemento inválido '{pref_elem}' para '{elem}' en nomenclatura binaria."
        )

    # Regla 4: Validación combinada de proporciones según valencias IUPAC (solo si reglas 1-3 pasaron)
    if not errores:
        n_func = PREFIJOS_NUMERICOS.get(prefijo_funcion.lower() if prefijo_funcion else None, 1)
        n_elem = PREFIJOS_NUMERICOS.get(prefijo_elemento.lower() if prefijo_elemento else None, 1)
        valencias = VALENCIAS_ELEMENTOS.get(elem, {}).get(func_norm, ())
        pares_validos = set()
        formulas_validas: List[str] = []
        simbolo = info["simbolo"]
        for v in valencias:
            if func_norm == "oxido":
                g = gcd(2, v)
                a, b = 2 // g, v // g
                pf = f"O{b if b > 1 else ''}"
            elif func_norm == "hidroxido":
                a, b = 1, v
                pf = f"(OH){b}" if b > 1 else "OH"
            else:  # hidruro
                a, b = 1, v
                pf = f"H{b if b > 1 else ''}"
            pares_validos.add((a, b))
            pe = f"{simbolo}{a if a > 1 else ''}"
            formulas_validas.append(f"{pe}{pf}")
        if valencias and (n_elem, n_func) not in pares_validos:
            p1 = f"{prefijo_funcion} " if prefijo_funcion else ""
            p2 = f"{prefijo_elemento} " if prefijo_elemento else ""
            nombre = f"{p1}{funcion} de {p2}{elemento}"
            errores.append(
                f"Proporción incorrecta: '{nombre}' no corresponde a ninguna valencia de "
                f"'{elem}' (fórmulas válidas: {', '.join(formulas_validas)})."
            )

    return errores


@dataclass
class ChemicalCompound:
    """Representación en tiempo de ejecución de un compuesto químico evaluado."""
    nombre: str
    formula: str
    masa_molar: float
    funcion: str
    elemento: str
    es_metal: bool
    n_funcion: int
    n_elemento: int

    def __str__(self) -> str:
        return f"{self.formula} ({self.nombre}, {self.masa_molar:.2f} g/mol)"


def construir_compuesto(
    prefijo_funcion: Optional[str],
    funcion: str,
    prefijo_elemento: Optional[str],
    elemento: str,
) -> ChemicalCompound:
    """Construye la fórmula molecular y calcula la masa molar (g/mol) del compuesto."""
    elem = elemento.lower()
    info = ELEMENTOS_QUIMICOS[elem]
    func_norm = normalizar_funcion(funcion)

    n_func = PREFIJOS_NUMERICOS.get(prefijo_funcion, 1)
    n_elem = PREFIJOS_NUMERICOS.get(prefijo_elemento, 1)
    simbolo = info["simbolo"]

    parte_elem = f"{simbolo}{n_elem if n_elem > 1 else ''}"
    if func_norm == "oxido":
        parte_func = f"O{n_func if n_func > 1 else ''}"
        masa_grupo = MASA_OXIGENO
    elif func_norm == "hidroxido":
        parte_func = f"(OH){n_func}" if n_func > 1 else "OH"
        masa_grupo = MASA_OH
    else:  # hidruro
        parte_func = f"H{n_func if n_func > 1 else ''}"
        masa_grupo = MASA_HIDROGENO

    formula = f"{parte_elem}{parte_func}"
    masa_molar = round(n_elem * info["masa_atomica"] + n_func * masa_grupo, 3)

    p1 = f"{prefijo_funcion} " if prefijo_funcion else ""
    p2 = f"{prefijo_elemento} " if prefijo_elemento else ""
    nombre = f"{p1}{funcion} de {p2}{elemento}"

    return ChemicalCompound(
        nombre=nombre,
        formula=formula,
        masa_molar=masa_molar,
        funcion=func_norm,
        elemento=elem,
        es_metal=info["es_metal"],
        n_funcion=n_func,
        n_elemento=n_elem,
    )


def format_runtime_value(value) -> str:
    """Da formato uniforme a los valores impresos por el intérprete."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        return f"{value:.2f}" if not value.is_integer() else f"{value:.1f}"
    if value is None:
        return "void"
    return str(value)