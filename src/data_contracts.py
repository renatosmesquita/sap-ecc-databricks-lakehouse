"""Contratos mínimos de dados para o projeto demonstrativo."""

TABLE_KEYS = {
    "mara": ["MATNR"],
    "makt": ["MATNR", "SPRAS"],
    "kna1": ["KUNNR"],
    "vbak": ["VBELN"],
    "vbap": ["VBELN", "POSNR"],
    "ekko": ["EBELN"],
    "ekpo": ["EBELN", "EBELP"],
}

REQUIRED_COLUMNS = {
    "mara": ["MATNR", "MTART", "MATKL", "MEINS"],
    "makt": ["MATNR", "SPRAS", "MAKTX"],
    "kna1": ["KUNNR", "NAME1", "LAND1"],
    "vbak": ["VBELN", "ERDAT", "AUART", "VKORG", "KUNNR", "WAERK"],
    "vbap": ["VBELN", "POSNR", "MATNR", "KWMENG", "NETWR"],
    "ekko": ["EBELN", "BUKRS", "LIFNR", "EKORG", "BEDAT", "WAERS"],
    "ekpo": ["EBELN", "EBELP", "MATNR", "WERKS", "MENGE", "NETPR", "PEINH"],
}

def missing_columns(table_name, actual_columns):
    expected = set(REQUIRED_COLUMNS[table_name.lower()])
    return sorted(expected - set(actual_columns))

def duplicate_key_count(rows, key_columns):
    seen = set()
    duplicates = 0
    for row in rows:
        key = tuple(row.get(column) for column in key_columns)
        if key in seen:
            duplicates += 1
        else:
            seen.add(key)
    return duplicates
