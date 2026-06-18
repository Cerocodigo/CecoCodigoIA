# core/services/modules/constants.py
# ==================================================
# Constantes compartidas para módulos dinámicos
# ==================================================

# =========================
# Validación de estructura general de metadata en modelos
# =========================
MODEL_REQUIRED_FIELDS = {
    "base": {
        "_id",
        "activo",
        "tabla",
        "display",
        "rol",
        "pk",
        "campos",
        "modulo",
    },
    "detalle_extra": {
        "fk",
    }
}

# =========================
# Validación de estructura general de campos en modelos
# =========================
FIELD_REQUIRED_FIELDS = {
    "visible",
    "nombre",
    "etiqueta",
    "tipo_base",
    "tipo_funcional",
    "requerido",
    "configuracion",
    "orden",
    "col",
    "area",
    "valor_default",
    "placeholder",
    "ayuda",
    "break",
    "gap",
    "gap_top"
}



# =========================
# Valores por defecto para campos faltantes en metadata de modelo
# =========================
MODEL_DEFAULTS = {
    "activo": True,
    "rol": "cabecera",
    "campos": [],
}

# =========================
# Valores por defecto para campos faltantes en metadata de campo
# =========================
FIELD_DEFAULTS = {
    "visible": True,
    "requerido": False,
    "configuracion": {},
    "col": 6,
    "valor_default": None,
    "placeholder": "",
    "ayuda": "",
    "break":False,
    "gap":'0',
    "gap_top":'0',
}

AREAS_ROL = {
    "maestro": {
        "areas_validas": ["Main-Arriba", "Side-Arriba", "Main-Abajo", "Side-Abajo"],
        "area_default": "Main-Arriba",
    },
    "cabecera": {
        "areas_validas": ["Main-Arriba", "Side-Arriba", "Main-Abajo", "Side-Abajo"],
        "area_default": "Main-Arriba",
    },
    "detalle": {
        "areas_validas": ["Main"],
        "area_default": "Main",
    }
}

ROLES_VALIDOS = set(AREAS_ROL.keys())


# =========================
# Definición de tipos funcionales y sus bases válidas (para validación y autocorrección)
# Tipo funcional → tipos base válidos y base default para autocorrección
# =========================
TIPO_FUNCIONAL_META = {
    "IdentificadorFiscal": {
        "bases_validas": {"string", "char", "text"},
        "base_default": "string",
        "permite_input": True,
    },
    "TextoSimple": {
        "bases_validas": {"string", "char", "text"},
        "base_default": "string",
        "permite_input": True,
    },
    "NumeroSimple": {
        "bases_validas": {"int", "integer", "decimal", "decimal2", "decimal4", "decimal6"},
        "base_default": "decimal2",
        "permite_input": True,
    },
    "NumeroSecuencial": {
        "bases_validas": {"int", "integer", "pk", "fk"},
        "base_default": "int",
        "permite_input": False,
    },
    "SistemaFecha": {
        "bases_validas": {"date", "datetime"},
        "base_default": "datetime",
        "permite_input": False,
    },
    "SistemaUsuario": {
        "bases_validas": {"string"},
        "base_default": "string",
        "permite_input": False,
    },
    "OpcionMultiple": {
        "bases_validas": {"string"},
        "base_default": "string",
        "permite_input": True,
    },
    "Referencia": {
        "bases_validas": {"fk", "int", "integer", "string"},
        "base_default": "fk",
        "permite_input": True,
    },
    "ReferenciaBuscador": {
        "bases_validas": {"fk", "int", "integer", "string"},
        "base_default": "fk",
        "permite_input": True,
    },
    "ReferenciaAdjunto": {
        "bases_validas": {"string", "decimal", "decimal2", "decimal4", "decimal6"},
        "base_default": "string",
        "permite_input": True,
    },
    "QueryBaseDatos": {
        "bases_validas": {"string", "decimal", "decimal2", "decimal4", "decimal6"},
        "base_default": "string",
        "permite_input": True,
    },
    "Operacion": {
        "bases_validas": {"decimal", "decimal2", "decimal4", "decimal6"},
        "base_default": "decimal2",
        "permite_input": False,
    },
    "FormatoTexto": {
        "bases_validas": {"string"},
        "base_default": "string",
        "permite_input": False,
    },
    "Condicional": {
        "bases_validas": {"string"},
        "base_default": "string",
        "permite_input": False,
    },
    "Archivo": {
        "bases_validas": {"string"},
        "base_default": "string",
        "permite_input": True,
    },
    "FormulaDetalle": {
        "bases_validas": {"decimal", "decimal2", "decimal4", "decimal6", "int", "integer"},
        "base_default": "decimal2",
        "permite_input": False,
    },
    "FechaRegistro": {
        "bases_validas": {'date', 'datetime'},
        "base_default": "date",
        "permite_input": False,
    },
    "LlaveExterna": {
        "bases_validas": {'int', 'fk'},
        "base_default": "fk",
        "permite_input": False,
    },
    

}

# =========================
# Para validación rápida de tipos funcionales en campos
# =========================
CECOD_TYPES = set(TIPO_FUNCIONAL_META.keys())


# =========================
# Definición de tipos base y su metadata asociada (para validación, autocorrección y generación de SQL)
# Tipo base → info de tipo SQL, valor default para autocorrección y función de casteo
# =========================

SQL_TYPE_META = {
    "pk": {
        "default": 0,
        "cast": int,
        "sql": "INT AUTO_INCREMENT PRIMARY KEY",
    },

    "string": {
        "default": "",
        "cast": str,
        "sql": "VARCHAR(255)",
    },
    "char": {
        "default": "",
        "cast": str,
        "sql": "CHAR(1)",
    },
    "text": {
        "default": " ",
        "cast": str,
        "sql": "TEXT",
    },

    "int": {
        "default": 0,
        "cast": int,
        "sql": "INT",
    },
    "integer": {
        "default": 0,
        "cast": int,
        "sql": "INT",
    },

    "decimal2": {
        "default": 0.00,
        "cast": float,
        "sql": "DECIMAL(10,2)",
    },
    "decimal4": {
        "default": 0.0000,
        "cast": float,
        "sql": "DECIMAL(10,4)",
    },
    "decimal6": {
        "default": 0.000000,
        "cast": float,
        "sql": "DECIMAL(10,6)",
    },

    "boolean": {
        "default": 0,
        "cast": int,
        "sql": "TINYINT(1)",
    },

    "date": {
        "default": "1900-01-01",
        "cast": str,
        "sql": "DATE",
    },
    "datetime": {
        "default": "1900-01-01 00:00:00",
        "cast": str,
        "sql": "DATETIME",
    },
    "time": {
        "default": "00:00:00",
        "cast": str,
        "sql": "TIME",
    },

    "fk": {
        "default": 0,
        "cast": int,
        "sql": "INT",
    },
}
# =========================
# Para validación rápida de tipos base en campos
# =========================
SQL_TYPES_KEYS = set(SQL_TYPE_META.keys())



# =========================
# Configuración de campos según tipo funcional (estructura esperada y valores por defecto para config faltante)
# NOTA: "defaults": None → no es autocorregible, requiere intervención manual
# =========================
CECOD_CONFIG_META = {
    "IdentificadorFiscal": {
        "structure": {"unico", "editable", "pais", "permite", "aplica"},
        "defaults": {
            "unico": "Si",
            "editable": "Si",
            "pais": "Ecuador",
            "permite": [], #["Cedula", "RUC", "Pasaporte", "Consumidor Final"],
            "aplica": {} # {"campo": "Opciones"} ,Opciones =  nombreCompleto, TipoAtsProveedor, TipoAtsCliente, TipoElectronico, Tipo
        },
    },
    "TextoSimple": {
        "structure": {"unico", "editable", "valor_predeterminado"},
        "defaults": {
            "unico": "No",
            "editable": "Si",
            "valor_predeterminado": "",
        },
    },

    "NumeroSimple": {
        "structure": {"min", "max"},
        "defaults": {
            "min": 0,
            "max": 999999,
        },
    },

    "NumeroSecuencial": {
        "structure": {"inicio", "incremento"},
        "defaults": {
            "inicio": 1,
            "incremento": 1,
        },
    },

    "SistemaFecha": {
        "structure": set(),
        "defaults": {},  # ✔ válido: config vacía
    },

    "SistemaUsuario": {
        "structure": {"modo"},
        "defaults": {
            "modo": "Usuario Actual",
        },
    },

    "OpcionMultiple": {
        "structure": {"opciones", "labels", "valor_predeterminado"},
        "defaults": {
            "opciones": [],
            "labels": {},
            "valor_predeterminado": None,
        },
    },

    "Referencia": {
        "structure": {
            "sql",
            "label_field",
            "value_field",
            "campo_principal",
            "valor_inicial",
        },
        "defaults": None,
    },

    "ReferenciaBuscador": {
        "structure": {
            "sql",
            "value_field",
            "label_field",
            "campos_filtrables",
            "valor_inicial",
            "ModuloIngresoRapido"
        },
        "defaults": None,
    },

    "ReferenciaAdjunto": {
        "structure": {"referencia", "campo_origen", "editable"},
        "defaults": None,
    },

    "QueryBaseDatos": {
        "structure": {"query", "parametros"},
        "defaults": None,
    },

    "Operacion": {
        "structure": {"formula"},
        "defaults": None,
    },

    "FormatoTexto": {
        "structure": {"template", "padding"},
        "defaults": None,
    },

    "Condicional": {
        "structure": {"condicional"},
        "defaults": None,
    },

    "Archivo": {
        "structure": {"acepta_archivo", "tamano_max_mb"},
        "defaults": {
            "acepta_archivo": "cualquiera",
            "tamano_max_mb": 10,
        },
    },

    "FormulaDetalle": {
        "structure": {"operacion", "campo", "tabla", "condicion"},
        "defaults": None,
    },

    "FechaRegistro": {
        "structure": {"editable"},
        "defaults": {
            "editable": "No",
        },
    },
    "LlaveExterna": {
        "structure": {"entidad", "campo"},
        "defaults":None
    },
}