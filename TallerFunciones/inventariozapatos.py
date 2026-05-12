try:
    inventario = [
        {"talla": 38, "color": "negro", "tipo": "tenis"},
        {"talla": 40, "color": "blanco", "tipo": "deportivo"},
    ]
    
    talla = int(input("ingrese la talla: "))
    color = input("ingrese el color: ").lower()
    tipo = input("ingrese el tipo de zapato: ").lower()
    
    disponible = False 
    
    for zapato in inventario:
        if zapato ["talla"] == talla and zapato["color"] == color and zapato["tipo"] == tipo:
            disponible = True     
    if disponible:
         print("el zapato esta disponible")
    else: 
         print("el zapato no esta disponible")
except ValueError:
    print("La talla debe ser numerica")
except Exception as e:
    print("Error:", e)