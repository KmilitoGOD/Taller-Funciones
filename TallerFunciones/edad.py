from datetime import datetime

try:
    fecha = input("Ingrese su fecha de nacimiento (YYYY-MM-DD): ")
    nacimiento = datetime.strptime(fecha, "%Y-%m-%d")
    hoy = datetime.today()
    edad = hoy.year - nacimiento.year
    if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
        edad -= 1

    print("La edad es:", edad, "años")

except ValueError:
    print("formato de fecha incorrecto")