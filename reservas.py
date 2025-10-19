import datetime

reservas = []  # Lista global temporal

def hacer_reserva():
    print("\n--- HACER UNA RESERVA ---")
    
    # Informar al usuario sobre los horarios del restaurante
    horario_apertura = "19:00 hs"
    horario_cierre = "23:59 hs"
    
    print(f"❗ Por favor, tenga en cuenta que los horarios del restaurante son de {horario_apertura} a {horario_cierre} ❗ \n")

    # Ingreso y validación del nombre de la reserva.
    while True:
        nombre = input("Ingrese su nombre: ").strip()
        if len(nombre) < 3:
            print("❌ El nombre debe tener al menos 3 caracteres.")
        elif not all(c.isalpha() or c.isspace() for c in nombre):
            print("❌ El nombre solo puede contener letras y espacios.")
        else:
            break
    
    # Ingreso y validación de la cantidad de personas
    while True:
        try:
            cantidad = int(input("Cantidad de personas: ").strip())
            if cantidad <= 0:
                print("❌ Por favor, ingrese un número mayor a 0.")
            else:
                break
        except ValueError:
            print("❌ Por favor, ingrese solo números.")
    
    # Bucle principal para validar fecha y hora
    while True:
        # Ingreso y validación de la fecha
        fecha_str = input("Fecha (DD/MM): ").strip()
        try:
            dia, mes = map(int, fecha_str.split("/"))
            if not (1 <= dia <= 31 and 1 <= mes <= 12):
                print("❌ Día o mes inválido.")
                continue
        except (ValueError, TypeError):
            print("❌ Formato inválido. Ingrese la fecha con el formato DD/MM (ej: 05/10).") 
            continue

        # Ingreso y validación de la hora
        hora_str = input("Hora (HH:MM): ").strip()
        try:
            h, min = map(int, hora_str.split(":"))
            if not (19 <= h <= 23 and 0 <= min <= 59):
                print(f"❌ Horario fuera del rango permitido ({horario_apertura} a {horario_cierre}).")
                continue
        except (ValueError, TypeError):
            print("❌ Formato inválido. Ingrese la hora con el formato HH:MM (ej: 20:30).")
            continue

        # === NUEVA VALIDACIÓN: FECHA PASADA ===
        ahora = datetime.datetime.now()
        # Asumimos el año actual para crear un objeto de fecha completo
        fecha_reserva = datetime.datetime(ahora.year, mes, dia, h, min)

        if fecha_reserva < ahora:
            print("❌ No puedes reservar en una fecha o hora que ya ha pasado.")
            continue

        # === NUEVA VALIDACIÓN: RESERVA EXISTENTE ===
        horario_ocupado = False
        for r in reservas:
            if r['fecha'] == fecha_str and r['hora'] == hora_str:
                horario_ocupado = True
                break
        
        if horario_ocupado:
            print(f"❌ Lo sentimos, la mesa para el {fecha_str} a las {hora_str}hs ya está reservada.")
            continue
        
        # Si todas las validaciones pasan, salimos del bucle
        break

    reserva = {
        "nombre": nombre,
        "personas": cantidad,
        "fecha": fecha_str,
        "hora": hora_str
    }
    reservas.append(reserva)
    print(f"\n✅ Reserva registrada para {nombre} el {fecha_str} a las {hora_str}hs.")


def mostrar_reservas():
    print("\n--- LISTA DE RESERVAS ---")
    if not reservas:
        print("No hay reservas registradas.")
        return
    for i, r in enumerate(reservas, start=1):
        print(f"{i}. {r['nombre']} - {r['personas']} personas - {r['fecha']} {r['hora']}")