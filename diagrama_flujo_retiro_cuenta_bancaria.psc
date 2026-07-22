Algoritmo sin_titulo
	saldoCuenta = 100
	Escribir "Ingrese la cantidad a retirar:"
	Leer cantidad
	Si cantidad <= saldoCuenta Entonces
		saldoCuenta = saldoCuenta - cantidad
		Escribir "Retiro exitoso, saldo restante: ", saldoCuenta
	SiNo
		Escribir "Fondos insuficientes"
	FinSi
FinAlgoritmo
