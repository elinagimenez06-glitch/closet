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

cambiar_estado(2, "prestada")

for nombre in outfits:
    no_estan = faltantes(nombre)
    if no_estan:
        print(f"{nombre}: no disponible, falta {', '.join(no_estan)}")
    else:
        print(f"{nombre}: disponible")