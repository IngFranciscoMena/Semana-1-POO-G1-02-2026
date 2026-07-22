# creo una variable llamada saldoCuenta
# y a esta variable le asigno el valor de 100
saldoCuenta = 100 # numerico

# creo una variable llamada cantidad
# y utilizo el metodo input de python
# para mostrar un mensaje y obtener un valor
# para almacenarlo en la variable cantidad
cantidad = int(input("Ingrese la cantidad a retirar: ")) 

# estructura de control para evaluar una condición
# si la cantidad a retirar es menor o igual al saldo de la cuenta
if cantidad <= saldoCuenta:
    # entonces le restamos al saldo de la cuenta la cantidad retirada
    saldoCuenta = saldoCuenta - cantidad
    # mostrar un mensaje indicando que el retiro fue exitoso 
    # y mostrando el saldo restante
    print(f"Retiro exitoso, saldo restante: {saldoCuenta}")
    print(f"Retiro exitoso, saldo restante: ", saldoCuenta)
    print("Retiro exitoso, saldo restante: " + str(saldoCuenta))
else:
    # de lo contrario si la cantidad fue mayor que el saldo de la cuenta
    # entonces imprimimos que no posee fondos suicientes
    print("Fondos insuficientes")

