# interes_compuesto
 programa en pyton para calcular el interes compuesto

## descripcion
Aplicacion de consola desarrollada en Visual Studio que permite calcular
el monto final de una inversion utilizando la formula del interes compuesto.
El programa tambien calcula el interes generado y permite repetir el proceso
las veces que el usuario lo desee.

## datos de entrada
- capital inicial
- tasa de interes (en decimal, ejemplo 0.05)
- numero de periodos

## proceso
Se aplica la formula del interes compuesto:

M = C (1 + i)^n

Donde:
C = capital inicial
i = tasa de interes
n = numero de periodos
M = monto final

Luego se calcula:
Interes = M - C

## salida
- monto final
- interes generado

## estructura del programa
- declaracion de variables
- entrada de datos con Console.ReadLine()
- calculo usando Math.Pow()
- impresion de resultados con Console.WriteLine()
- ciclo While para repetir el calculo

## ejecucion
1. Abrir Visual Studio
2. Crear un proyecto de tipo Aplicacion de Consola
3. Pegar el codigo en Module1.vb
4. Ejecutar con F5
