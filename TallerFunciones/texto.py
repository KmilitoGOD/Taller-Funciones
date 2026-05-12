try:
    archivo = open("palabras.txt", "w")

    for i in range(10):
        palabra = input(f"Ingrese la palabra {i+1}: ")
        archivo.write(palabra + "\n")

    archivo.close()

    print("Palabras guardadas correctamente en palabras.txt")

except Exception as e:
    print("Ocurrió un error:", e)