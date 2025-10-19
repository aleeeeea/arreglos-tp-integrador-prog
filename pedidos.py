import json

# Lista global para guardar todos los pedidos
pedidos_registrados = []

def hacer_pedido():
    print("\n--- HACER UN PEDIDO ---")

    try:
        with open("datos/platos.json", "r") as archivo:
            platos = json.load(archivo)
    except FileNotFoundError:
        print("No se encontró el archivo de platos.")
        return
    except json.JSONDecodeError:
        print("Error al leer el archivo de platos.")
        return

    # Mostrar menú simple
    for p in platos:
        print(f"{p['id']}. {p['nombre']} - ${p['precio']}")

    pedido_actual = []
    total = 0

    # Ingreso y validación del nombre para el pedido
    while True:
        nombre = input("\nIngrese su nombre: ").strip()
        if len(nombre) < 3:
            print("❌ El nombre debe tener al menos 3 caracteres.")
        elif not all(c.isalpha() or c.isspace() for c in nombre):
            print("❌ El nombre solo puede contener letras y espacios.")
        else:
            break
    
    # Ingreso y validación de platos del pedido
    while True:
        opcion = input("\nIngrese el ID del plato (o 'fin' para terminar): ").strip().lower()
        if opcion == "fin":
            break

        if not opcion.isdigit():
            print("❌ Por favor ingrese un número válido.")
            continue

        opcion = int(opcion)
        plato = next((p for p in platos if p["id"] == opcion), None)

        if plato:
            pedido_actual.append(plato)
            total += plato["precio"]
            print(f"✅ {plato['nombre']} agregado al pedido.")
        else:
            print("❌ ID inválido, intente nuevamente.")
            
    if pedido_actual:
        print("\n--- RESUMEN DEL PEDIDO ---")
        print(f"Pedido para {nombre}")
        for p in pedido_actual:
            print(f"- {p['nombre']} (${p['precio']})")
        print(f"TOTAL: ${total}")
        
        # Guardamos el pedido completo en la lista global
        pedido_guardado = {
            "cliente": nombre,
            "platos": pedido_actual,
            "total": total
        }
        pedidos_registrados.append(pedido_guardado)
        print("\n✅ ¡Pedido registrado con éxito!")
        
    else:
        print("No se agregó ningún plato al pedido.")

# --- NUEVA FUNCIÓN ---
def mostrar_pedidos():
    print("\n--- LISTA DE PEDIDOS REGISTRADOS ---")
    if not pedidos_registrados:
        print("No hay pedidos registrados.")
        return
    
    for i, pedido in enumerate(pedidos_registrados, start=1):
        print(f"\n{i}. Pedido de: {pedido['cliente']}")
        for plato in pedido['platos']:
            print(f"   - {plato['nombre']} (${plato['precio']})")
        print(f"   TOTAL: ${pedido['total']}")
