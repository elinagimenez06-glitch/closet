prendas = {
    1: {"nombre": "Jean azul", "categoria": "pantalón", "estado": "disponible"},
    2: {"nombre": "Remera blanca", "categoria": "remera", "estado": "disponible"},
}

outfits = {
    "Casual": [1, 2],
}

def faltantes(nombre_outfit):
    resultado = []
    for id_prenda in outfits[nombre_outfit]:
        prenda = prendas[id_prenda]
        if prenda["estado"] != "disponible":
            resultado.append(f'{prenda["nombre"]} ({prenda["estado"]})')
    return resultado

def cambiar_estado(id_prenda, nuevo_estado):
    prendas[id_prenda]["estado"] = nuevo_estado

def agregar_prenda(nombre, categoria):
    nuevo_id = max(prendas, default=0) + 1
    prendas[nuevo_id] = {"nombre": nombre, "categoria": categoria, "estado": "disponible"}
    return nuevo_id

def crear_outfit(nombre, ids):
    for id_prenda in ids:
        if id_prenda not in prendas:
            print(f"No existe la prenda {id_prenda}")
            return
    outfits[nombre] = ids

campera = agregar_prenda("Campera de cuero", "abrigo")
crear_outfit("Noche", [1, campera])

cambiar_estado(2, "prestada")

for nombre in outfits:
    no_estan = faltantes(nombre)
    if no_estan:
        print(f"{nombre}: no disponible, falta {', '.join(no_estan)}")
    else:
        print(f"{nombre}: disponible")