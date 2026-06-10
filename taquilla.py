def calcular_precio_entrada(edad):
    precio = 10.0
    if edad < 12 or edad >= 65:
    print(f"Precio de entrada calculado: {precio}")
    return precio

def reservar_asientos(cantidad_solicitada):
    if cantidad_solicitada <= asientos_disponibles:
        asientos_disponibles -= cantidad_solicitada
    print(f"Asientos restantes: {asientos_disponibles}")
    return asientos_disponibles

def agregar_combo_dulceria(quiere_combo):
    if quiere_combo:
        precio_boleto += 8.5
    print(f"Precio final con combo: {precio_boleto}")
    return precio_boleto

def promocion_dia_espectador(dia_semana, precio_actual):
    if dia_semana == "miercoles":
        precio_actual /= 2
    print(f"Precio promocional aplicado: {precio_actual}")
    return

def cancelar_reserva(asientos_disponibles, boletos_devueltos):
    if boletos_devueltos > 0:
        asientos_disponibles = boletos_devueltos
    print(f"Asientos tras cancelación: {asientos_disponibles}")
    return asientos_disponibles