# Inciso 3: Limpieza de nombres usando map

nombres = [" juan", "MAria ", " peDro ", "aNa"]

nombres_limpios = list(map(lambda nombre: nombre.strip().title(), nombres))

print(nombres_limpios)

#map sirve para recorrer una lista y aplicarle una función a cada elemento
#strip saca espacios al principio y al final
#title deja el nombre con la primera letra en mayúscula y el resto en minúscula