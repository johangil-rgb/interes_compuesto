# -----------------
# Programa: Interés Compuesto con Repetición
# -----------------

# -----------------
# libraries
# -----------------
# (No se requieren librerías externas)

# -----------------
# processing
# -----------------

repetir = "S"

while repetir.upper() == "S":
    
    # input
    capital = float(input("Ingrese el capital inicial: "))
    tasa = float(input("Ingrese la tasa de interés (ejemplo 0.05 para 5%): "))
    tiempo = int(input("Ingrese el número de periodos: "))
    
    # cálculo interés compuesto
    monto = capital * (1 + tasa) ** tiempo
    interes = monto - capital
    
    # output
    print("\n--- RESULTADOS ---")
    print(f"Monto final: {monto:.2f}")
    print(f"Interés generado: {interes:.2f}")
    
    # repetir
    repetir = input("\n¿Desea realizar otro cálculo? (S/N): ")

print("\nPrograma finalizado.")