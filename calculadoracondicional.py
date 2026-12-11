print("===============================")
print("        mi calculadora         ")
print("===============================")
while true:
    print("")
    print("¿qué operación deseas realizar?")
    print("1.sumar")
    print("2.resta")
    print("3.multip")
    print("4.división")
    print("5.potencia")
    print("6.radiación")

    if opcion == "1":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)
   
    if opcion == "2":
         num1 = input("ingresa el primer número: ")
        mun1 = int(num1)
        num2 = input("ingresa elsegundo número: ")
        num2 = int(num2)
    print("el resultado de la resta es:",num1-num2)
   
   if opcion == "3": 
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2) 
        print("el resultado de la multiplicasión es:",num1*num2)
  
   if opcion == "4":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2).
        print("el resultado de la divición es:",num1/num2)
    
     if opción == "5":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la potencia es:",num1**num2)
   
    if opcion == "6":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num1 = int(num2)
        print = input("el resultado de la radicación es:",num1**(1/num2))  
        elif opcion == "7":
    print("¡gracias por usar la calculadora!")
        break 

    else:
      print("Opción incorrecta. Intenta nuevamente. ")

      print("======================================")
      print("            ¡HASTA PRONTO!             ")
      print("======================================")
