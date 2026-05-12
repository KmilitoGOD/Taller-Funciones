
try:
    sueldo = float(input("Ingrese el sueldo mensual: "))

    pago_quincena = sueldo / 2
    auxilio_transporte = 200000
    total = pago_quincena + auxilio_transporte

    print("Pago de 15 días:", pago_quincena)
    print("Auxilio de transporte:", auxilio_transporte)
    print("Total a pagar:", total)

except ValueError:
    print("Debe ingresar un número válido")