# Ejercicio 1: Verificador de Mayúsculas usando startswith

empieza_con_p = lambda palabra: palabra.startswith("P")
#Para entender, primero la variable, despues, con "lambda palabra" recibo 
#un dato llamado palabra y devuelve True o False según si empieza con "P" mayúscula.
print(empieza_con_p("Profesor"))
print(empieza_con_p("python"))
print(empieza_con_p("Perro"))
print(empieza_con_p("Casa"))