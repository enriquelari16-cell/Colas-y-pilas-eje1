import collections

while True:
    print("\nMenú de Ejemplos con Colas (FIFO) - Usa collections.deque")
    print("1. Gestión de una cola de impresión")
    print("2. Turnos de atención al cliente")
    print("3. Buffer de video")
    print("4. Gestión de procesos de CPU")
    print("5. Envío de mensajes en red")
    print("0. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        # Ejemplo 1: Gestión de una cola de impresión
        print("\n--- Gestión de cola de impresión ---")
        cola = collections.deque()
        documentos = ["doc1.pdf", "doc2.txt", "doc3.jpg"]
        for doc in documentos:
            cola.append(doc)  # Insertar en cola (FIFO)
            print(f"Documento '{doc}' agregado a la cola. Cola: {list(cola)}")
        while cola:
            imprimir = input("¿Imprimir siguiente documento? (s/n): ")
            if imprimir.lower() == "s":
                siguiente = cola.popleft()  # Eliminar de cola (FIFO)
                print(f"Imprimiendo '{siguiente}'. Cola restante: {list(cola)}")
            else:
                break
        if not cola:  # Verificar vacía
            print("Todos los documentos impresos, cola vacía.")
    
    elif opcion == "2":
        # Ejemplo 2: Turnos de atención al cliente
        print("\n--- Turnos de atención al cliente ---")
        cola = collections.deque()
        clientes = ["Cliente A", "Cliente B", "Cliente C"]
        for cliente in clientes:
            cola.append(cliente)  # Insertar en cola
            print(f"'{cliente}' agregado a la cola de turnos. Cola: {list(cola)}")
        while cola:
            atender = input("¿Atender al siguiente cliente? (s/n): ")
            if atender.lower() == "s":
                siguiente = cola.popleft()  # Eliminar (FIFO)
                print(f"Atendiendo a '{siguiente}'. Cola restante: {list(cola)}")
            else:
                break
        if not cola:  # Verificar vacía
            print("Todos los clientes atendidos, cola vacía.")
    
    elif opcion == "3":
        # Ejemplo 3: Buffer de video (simulando frames)
        print("\n--- Buffer de video ---")
        cola = collections.deque(maxlen=5)  # Simular límite para "lleno"
        frames = ["frame1", "frame2", "frame3", "frame4", "frame5", "frame6"]
        for frame in frames:
            if len(cola) == cola.maxlen:  # Verificar si llena
                print(f"Buffer lleno, descartando '{cola.popleft()}' para insertar '{frame}'.")
            cola.append(frame)  # Insertar en cola
            print(f"Frame '{frame}' agregado al buffer. Buffer: {list(cola)}")
        while cola:
            reproducir = input("¿Reproducir siguiente frame? (s/n): ")
            if reproducir.lower() == "s":
                siguiente = cola.popleft()  # Eliminar (FIFO)
                print(f"Reproduciendo '{siguiente}'. Buffer restante: {list(cola)}")
            else:
                break
        if not cola:  # Verificar vacía
            print("Buffer vacío, reproducción terminada.")
    
    elif opcion == "4":
        # Ejemplo 4: Gestión de procesos de CPU
        print("\n--- Gestión de procesos de CPU ---")
        cola = collections.deque()
        procesos = ["Proceso P1", "Proceso P2", "Proceso P3"]
        for proceso in procesos:
            cola.append(proceso)  # Insertar en cola
            print(f"'{proceso}' agregado a la cola de CPU. Cola: {list(cola)}")
        while cola:
            ejecutar = input("¿Ejecutar siguiente proceso? (s/n): ")
            if ejecutar.lower() == "s":
                siguiente = cola.popleft()  # Eliminar (FIFO)
                print(f"Ejecutando '{siguiente}'. Cola restante: {list(cola)}")
            else:
                break
        if not cola:  # Verificar vacía
            print("Todos los procesos ejecutados, cola vacía.")
    
    elif opcion == "5":
        # Ejemplo 5: Envío de mensajes en red
        print("\n--- Envío de mensajes en red ---")
        cola = collections.deque()
        mensajes = ["Mensaje 1", "Mensaje 2", "Mensaje 3"]
        for msg in mensajes:
            cola.append(msg)  # Insertar en cola
            print(f"'{msg}' agregado a la cola de envío. Cola: {list(cola)}")
        while cola:
            enviar = input("¿Enviar siguiente mensaje? (s/n): ")
            if enviar.lower() == "s":
                siguiente = cola.popleft()  # Eliminar (FIFO)
                print(f"Enviando '{siguiente}'. Cola restante: {list(cola)}")
            else:
                break
        if not cola:  # Verificar vacía
            print("Todos los mensajes enviados, cola vacía.")
    
    elif opcion == "0":
        print("Saliendo...")
        break
    
    else:
        print("Opción inválida.")