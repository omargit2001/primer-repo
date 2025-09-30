from datetime import datetime
def leer_fecha(prompt):
    while True:
        fecha_str = input(prompt).strip()
        try:
            datetime.strptime(fecha_str, "%d/%m/%Y")
            return fecha_str
        except ValueError:
            print("  * Fecha inválida. Usa formato dd/mm/yyyy.")
def leer_telefono(prompt, min_len=7):
    while True:
        tel = input(prompt).strip()
        if tel.isdigit() and len(tel) >= min_len:
            return tel
        print(f"  * Teléfono inválido. Debe tener al menos {min_len} dígitos y solo números.")
def leer_no_vacio(prompt):
    while True:
        v=input(prompt).strip()
        if v:
            return v
        print("  no puede estar vacio  ")
def leer_entero_min(prompt, minimo = 1):
    while True:
        txt = input(prompt).strip()
        try:
            n = int(txt)
            if n >= minimo:
                return n
            print(f"   * Debe ser >= {minimo}.")
        except ValueError:
            print("Debe ser un nuevo entero.")
def leer_email(prompt):
    while True:
        e = input(prompt).strip()
        if "@" in e:
            return e
        print(" * Email invalido (debe contener '@')")
def leer_activo_bool(prompt, default=True):
    while True:
        txt = input(f"{prompt} [{'s' if default else 'n'}]: ").strip().lower()
        if txt == "":
            return default
        if txt in ("s", "si", "y", "yes", "true", "t", "1"):
            return True
        if txt in ("n", "no", "false", "f", "0"):
            return False
        print("  * Responde 's' o 'n' (o Enter para dejar por defecto).")