import collections

while True:
    print("\nMenú de Ejemplos con Pilas (LIFO) - Usa collections.deque")
    print("1. Balanceo de paréntesis")
    print("2. Conversión de infijo a prefijo")
    print("3. Evaluación de postfijo")
    print("4. Historial de deshacer")
    print("5. Inversión de cadenas")
    print("0. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        # Ejemplo 1: Balanceo de paréntesis
        print("\n--- Balanceo de paréntesis ---")
        expresion = input("Ingresa una expresión con paréntesis: ")
        pila = collections.deque()
        balanceado = True
        for char in expresion:
            if char in "([{":
                pila.append(char)  # Insertar en pila (LIFO)
                print(f"Insertado '{char}' en pila. Pila: {list(pila)}")
            elif char in ")]}":
                if not pila:  # Verificar si está vacía
                    balanceado = False
                    print("Pila vacía, paréntesis desbalanceado.")
                    break
                top = pila.pop()  # Eliminar de pila (LIFO)
                print(f"Eliminado '{top}' de pila. Pila: {list(pila)}")
                if (char == ")" and top != "(") or (char == "]" and top != "[") or (char == "}" and top != "{"):
                    balanceado = False
                    break
        if balanceado and not pila:  # Verificar si está vacía al final
            print("Expresión balanceada.")
        else:
            print("Expresión no balanceada.")
    
    elif opcion == "2":
        # Ejemplo 2: Conversión de infijo a prefijo (simplificada, asumiendo expresiones simples)
        print("\n--- Conversión de infijo a prefijo ---")
        # Nota: Esta es una implementación básica; en la práctica, requiere más lógica para operadores.
        infijo = input("Ingresa expresión infija (ej: A+B): ").split()
        pila = collections.deque()
        prefijo = []
        for token in reversed(infijo):  # Procesar en reversa para prefijo
            if token.isalnum():
                prefijo.append(token)
            else:
                pila.append(token)  # Insertar operador en pila
                print(f"Insertado operador '{token}' en pila. Pila: {list(pila)}")
        while pila:
            op = pila.pop()  # Eliminar de pila
            print(f"Eliminado operador '{op}' de pila. Pila: {list(pila)}")
            prefijo.append(op)
        prefijo.reverse()
        print("Expresión prefija:", " ".join(prefijo))
        if not pila:  # Verificar vacía
            print("Conversión completada, pila vacía.")
    
    elif opcion == "3":
        # Ejemplo 3: Evaluación de postfijo
        print("\n--- Evaluación de postfijo ---")
        postfijo = input("Ingresa expresión postfija (ej: 2 3 +): ").split()
        pila = collections.deque()
        for token in postfijo:
            if token.isdigit():
                pila.append(int(token))  # Insertar número
                print(f"Insertado número {token} en pila. Pila: {list(pila)}")
            else:
                if len(pila) < 2:  # Verificar si no hay suficientes operandos
                    print("Error: insuficientes operandos.")
                    break
                b = pila.pop()  # Eliminar (LIFO)
                a = pila.pop()  # Eliminar (LIFO)
                print(f"Eliminados {a} y {b} de pila. Pila: {list(pila)}")
                if token == "+":
                    pila.append(a + b)
                elif token == "-":
                    pila.append(a - b)
                elif token == "*":
                    pila.append(a * b)
                elif token == "/":
                    pila.append(a / b)
                print(f"Resultado parcial insertado en pila. Pila: {list(pila)}")
        if pila and len(pila) == 1:
            print("Resultado final:", pila.pop())
            if not pila:  # Verificar vacía
                print("Evaluación completada, pila vacía.")
    
    elif opcion == "4":
        # Ejemplo 4: Historial de deshacer (simulando acciones)
        print("\n--- Historial de deshacer ---")
        pila = collections.deque()
        acciones = ["escribir 'hola'", "borrar palabra", "agregar 'mundo'"]
        for accion in acciones:
            pila.append(accion)  # Insertar acción
            print(f"Acción '{accion}' insertada en pila. Pila: {list(pila)}")
        while pila:
            deshacer = input("¿Deshacer última acción? (s/n): ")
            if deshacer.lower() == "s":
                ultima = pila.pop()  # Eliminar (LIFO)
                print(f"Deshecha: '{ultima}'. Pila: {list(pila)}")
            else:
                break
        if not pila:  # Verificar vacía
            print("Todas las acciones deshechas, pila vacía.")
    
    elif opcion == "5":
        # Ejemplo 5: Inversión de cadenas
        print("\n--- Inversión de cadenas ---")
        cadena = input("Ingresa una cadena: ")
        pila = collections.deque()
        for char in cadena:
            pila.append(char)  # Insertar caracter
            print(f"Insertado '{char}' en pila. Pila: {list(pila)}")
        invertida = ""
        while pila:
            invertida += pila.pop()  # Eliminar (LIFO) para invertir
            print(f"Eliminado caracter, pila restante: {list(pila)}")
        print("Cadena invertida:", invertida)
        if not pila:  # Verificar vacía
            print("Inversión completada, pila vacía.")
    
    elif opcion == "0":
        print("Saliendo...")
        break
    
    else:
        print("Opción inválida.")