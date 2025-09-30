from datetime import datetime
from utils import leer_no_vacio, leer_entero_min, leer_email, leer_activo_bool, leer_fecha, leer_telefono
CAMPOS = ["codigo", "nombre", "carrera", "semestre", "email", "activo","telefono","fecha_nacimiento", "direccion"]  # activo: bool

def datos_demo():
    """Devuelve lista inicial (simple). Puedes ajustarla si quieres."""
    return [
        {"codigo": "A001", "nombre": "Ana Perez",   "carrera": "SIS", "semestre": 1, "email": "ana@ucb.bo",  "activo": True,
         "telefono": "73424043", "fecha_nacimiento": "27/04/2001", "direccion": "Manuel de zudañes #12"},
        {"codigo": "A002", "nombre": "Luis Rivera", "carrera": "SIS", "semestre": 2, "email": "luis@ucb.bo", "activo": True,
         "telefono": "70304050", "fecha_nacimiento": "05/05/2030", "direccion": "Nicolas Ortiz #246"},
        {"codigo": "A003", "nombre": "Carla Gomez", "carrera": "ADM", "semestre": 3, "email": "carla@ucb.bo","activo": True,
         "telefono": "78797978", "fecha_nacimiento": "14/14/2014", "direccion": "Libertadores #100"},
    ]

def buscar_por_codigo(data, codigo):
    for i, a in enumerate(data):
        if a.get("codigo") == codigo:
            return i
    return -1

# ====== Operaciones CRUD ======
def registrar(data):
    print("\n> Registrar alumno")

    codigo = leer_no_vacio("Código: ")
    if buscar_por_codigo(data, codigo) != -1:
        print("  * Código ya existe. No se puede registrar.")
        return

    nombre = leer_no_vacio("Nombre: ")
    carrera = leer_no_vacio("Carrera: ")
    semestre = leer_entero_min("Semestre (>=1): ")
    email = leer_email("Email: ")
    activo = leer_activo_bool("¿Activo?", default=True)
    telefono = leer_telefono("Teléfono: ")
    fecha_nacimiento = leer_fecha("Fecha de nacimiento (dd/mm/yyyy): ")
    direccion = leer_no_vacio("Dirección: ")

    alumno = {
        "codigo": codigo,
        "nombre": nombre,
        "carrera": carrera,
        "semestre": semestre,
        "email": email,
        "activo": activo,
        "telefono": telefono,
        "fecha_nacimiento": fecha_nacimiento,
        "direccion": direccion
    }

    data.append(alumno)
    print("Alumno registrado correctamente.")

def buscar(data):
    print("\n> Buscar alumno")
    codigo = input("Código: ").strip()
    idx = buscar_por_codigo(data, codigo)
    if idx == -1:
        print("alumno no encontrado.")
        return
    alumno = data[idx]
    print("alumno encontrado:")
    for campo in CAMPOS:
        print(f"    {campo}: {alumno.get(campo)}")

def actualizar(data):
    print("\n> Actualizar alumno")
    codigo = input("Código del alumno a actualizar: ").strip()
    idx = buscar_por_codigo(data, codigo)
    if idx == -1:
        print(" Alumno no encontrado.")
        return

    alumno = data[idx]
    print("  (Enter para mantener valor actual)\n")

    nombre = input(f"Nombre [{alumno['nombre']}]: ").strip() or alumno['nombre']
    carrera = input(f"Carrera [{alumno['carrera']}]: ").strip() or alumno['carrera']

    sem_input = input(f"Semestre [{alumno['semestre']}]: ").strip()
    if sem_input:
        try:
            semestre = int(sem_input)
            if semestre < 1:
                print("  * Semestre inválido.")
                return
        except:
            print("  * Semestre debe ser un número.")
            return
    else:
        semestre = alumno['semestre']

    email = input(f"Email [{alumno['email']}]: ").strip() or alumno['email']
    if "@" not in email:
        print("  * Email inválido.")
        return

    activo = leer_activo_bool("¿Activo?", default=alumno['activo'])

    tel_input = input(f"Teléfono [{alumno['telefono']}]: ").strip()
    if tel_input:
        if not tel_input.isdigit() or len(tel_input) < 7:
            print("  * Teléfono inválido. Debe tener al menos 7 dígitos.")
            return
        telefono = tel_input
    else:
        telefono = alumno['telefono']

    fecha_input = input(f"Fecha nacimiento [{alumno['fecha_nacimiento']}]: ").strip()
    if fecha_input:
        try:
            datetime.strptime(fecha_input, "%d/%m/%Y")
            fecha_nacimiento = fecha_input
        except ValueError:
            print("  * Fecha inválida. Usa formato dd/mm/yyyy.")
            return
    else:
        fecha_nacimiento = alumno['fecha_nacimiento']
    direccion = input(f"Dirección [{alumno['direccion']}]: ").strip() or alumno['direccion']

    alumno.update({
        "nombre": nombre,
        "carrera": carrera,
        "semestre": semestre,
        "email": email,
        "activo": activo,
        "telefono": telefono,
        "fecha_nacimiento": fecha_nacimiento,
        "direccion": direccion
    })

    print("Alumno actualizado.")
def dar_de_baja(data):
    print("\n> Dar de baja")
    codigo = input("Código: ").strip()
    idx = buscar_por_codigo(data, codigo)
    if idx == -1:
        print("Alumno no encontrado.")
        return
    data[idx]["activo"] = False
    print("Alumno dado de baja correctamente.")

def listar(data):
    print("\n> Listado de alumnos")
    if not data:
        print("  No hay alumnos registrados.")
        return
    for alumno in data:
        estado = "Activo" if alumno["activo"] else "Inactivo"
        print(f"- {alumno['codigo']}: {alumno['nombre']} | {alumno['carrera']} | Sem: {alumno['semestre']} | "
            f"{alumno['email']} | {alumno['telefono']} | {alumno['fecha_nacimiento']} | {estado}")
def reporte(data):
    print("\n> Reporte de alumnos")
    print("1) Todos los alumnos")
    print("2) Filtrar por semestre")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        listar(data)
    elif opcion == "2":
        try:
            semestre = int(input("Ingrese el semestre a filtrar: "))
        except ValueError:
            print("  * Semestre inválido.")
            return

        filtrados = [a for a in data if a['semestre'] == semestre]
        if not filtrados:
            print("  No se encontraron alumnos en ese semestre.")
            return

        print(f"  Alumnos en semestre {semestre}:")
        for alumno in filtrados:
            estado = "Activo" if alumno["activo"] else "Inactivo"
            print(f"- {alumno['codigo']}: {alumno['nombre']} | {alumno['carrera']} | {alumno['email']} | {alumno['telefono']} | {estado}")
    else:
        print("  * Opción inválida.")