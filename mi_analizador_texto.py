print("Bienvenido al analizador de texto.")
print("----------------------------------")

texto = input("Para empezar, introduce un texto: ")
texto = texto.lower()

lista_letras = []
print("Ahora introduce tres letras para contar cuántas veces aparecen en el texto.")
letra1 = input("Introduce la primera letra: ")
letra1 = letra1.lower()
lista_letras.append(letra1)
letra2 = input("Introduce la segunda letra: ")
letra2 = letra2.lower()
lista_letras.append(letra2)
letra3 = input("Introduce la tercera letra: ")
letra3 = letra3.lower()
lista_letras.append(letra3)

contador_letra1 = texto.count(lista_letras[0])
contador_letra2 = texto.count(lista_letras[1])
contador_letra3 = texto.count(lista_letras[2])

print(f"La letra {lista_letras[0]} aparece {contador_letra1} veces en el texto.")
print(f"La letra {lista_letras[1]} aparece {contador_letra2} veces en el texto.")
print(f"La letra {lista_letras[2]} aparece {contador_letra3} veces en el texto.")

input("Pulsa ENTER para continuar...")

print("A continuación se van a contar cuántas palabras hay en el texto.")
input("Pulsa ENTER para continuar...")
lista_palabras = texto.split(" ")
contador_palabras = len(lista_palabras)
print(f"El texto tiene {contador_palabras} palabras.")
input("Pulsa ENTER para continuar...")

print("A continuación se va a mostrar la primera y última letra del texto.")
input("Pulsa ENTER para continuar...")
primera_letra = texto[0]
ultima_letra = texto[-1]
print(f"La primera letra del texto es {primera_letra} y la última {ultima_letra}")
input("Pulsa ENTER para continuar...")

print("Ahora se mostrará el texto en orden inverso.")
input("Pulsa ENTER para continuar...")
texto_inverso = texto[::-1]
print(f"El texto invertido queda: {texto_inverso}")
input("Pulsa ENTER para continuar...")

print("¿Aparece la palabra 'python'?")
input("Pulsa ENTER para continuar...")
respuesta = {False: "NO aparece 'python' en el texto", True: "SI aparece 'python' en el texto"}
aparece_python = "python" in texto
print(f"{respuesta[aparece_python]}")

input("Pulsa ENTER para finalizar el programa.")