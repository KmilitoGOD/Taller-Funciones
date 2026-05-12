try:
    correo = input ("ingrese un correo: ")
    
    if "@" in correo and "." in correo:
        print("correo valido")
    
    else:
        raise ValueError("El correo no es valido")
except ValueError as error:
    print(error)