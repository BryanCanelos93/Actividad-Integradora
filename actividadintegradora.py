def validar_cedula_ecuatoriana(cedula):
    # Limpiar la entrada de espacios o guiones
    cedula = cedula.strip().replace('-', '')

    # Verificar que la cédula tenga 10 dígitos
    if not cedula.isdigit() or len(cedula) != 10:
        return False

    # Extraer los dos primeros dígitos para verificar la provincia
    provincia = int(cedula[:2])
    # La provincia 30 es válida para ecuatorianos en el exterior
    if not (1 <= provincia <= 24 or provincia == 30):
        return False

    # Extraer el tercer dígito
    tercer_digito = int(cedula[2])
    if not (0 <= tercer_digito <= 5):
        return False

    # Aplicar el algoritmo Módulo 10
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for i in range(9):
        digito = int(cedula[i])
        producto = digito * coeficientes[i]
        # Si el producto es mayor a 9, se le resta 9
        suma += producto - 9 if producto >= 10 else producto

    # Calcular el dígito verificador esperado
    residuo = suma % 10
    digito_esperado = 0 if residuo == 0 else 10 - residuo

    # Comparar con el último dígito de la cédula
    return digito_esperado == int(cedula[9])

print("Validación de Cédula Ecuatoriana")
cedula_input = input("Ingresa tu cédula ecuatoriana: ")
if validar_cedula_ecuatoriana(cedula_input):
    print("La cédula es válida.")
else:
    print("La cédula no es válida.")

def calcular_nomina(
    salario_base,
    horas_extras,
    tarifa_hora_normal,
    porcentaje_seguro_social,
    otras_deducciones,
):
    # Cálculo de horas extras (ej. tarifa a 1.5x)
    pago_horas_extras = horas_extras * (tarifa_hora_normal * 1.5)

    # Total devengado
    salario_bruto = salario_base + pago_horas_extras

    # Cálculo del seguro social sobre el salario bruto
    descuento_seguro = salario_bruto * (porcentaje_seguro_social / 100)

    # Total deducciones
    total_deducciones = descuento_seguro + otras_deducciones

    # Salario neto
    salario_neto = salario_bruto - total_deducciones

    return salario_bruto, pago_horas_extras, descuento_seguro, salario_neto


# Entrada de datos
salario = float(input("Ingresa el salario base: "))
tarifa_hr = float(input("Ingresa la tarifa por hora normal: "))
hrs_extras = float(input("Ingresa la cantidad de horas extras trabajadas: "))
porc_seguro = float(
    input("Ingresa el porcentaje de deducción del seguro social (ej. 9.45): ")
)
deducciones_extra = float(input("Ingresa otras deducciones adicionales: "))

bruto, pago_he, seg_soc, neto = calcular_nomina(
    salario, hrs_extras, tarifa_hr, porc_seguro, deducciones_extra
)

print("\n--- Resumen de Nómina ---")
print(f"Pago por horas extras: {pago_he:.2f}")
print(f"Salario bruto total: {bruto:.2f}")
print(f"Descuento de seguro social: {seg_soc:.2f}")
print(f"Salario neto a pagar: {neto:.2f}")


# Mejora (Manuel Arce): cálculo referencial del fondo de reserva (8.33 % del salario bruto)
fondo_reserva = bruto * 0.0833
print(f"Fondo de reserva (referencial 8.33 %): {fondo_reserva:.2f}")
print(f"Neto + fondo de reserva (referencial): {neto + fondo_reserva:.2f}")