# ==============================
# Clase Entrega
# ==============================

class Entrega:
    """
    Representa una entrega de café realizada por un socio.

    Atributos:
        id_entrega (int): Identificador único de la entrega.
        fecha (str): Fecha en la que se realiza la entrega.
        peso_kg (float): Cantidad de café entregado en kilogramos.
        calidad (str): Nivel de calidad del café (ALTA, MEDIA o BAJA).

    Métodos:
        calcular_precio_kg(): Retorna el precio por kilogramo según la calidad.
        calcular_pago(): Calcula el valor total a pagar por la entrega.
    """

    def __init__(self, id_entrega, fecha, peso_kg, calidad):
        """
        Inicializa una nueva entrega.

        Args:
            id_entrega (int): Identificador de la entrega.
            fecha (str): Fecha de la entrega.
            peso_kg (float): Peso del café en kilogramos.
            calidad (str): Calidad del café.
        """
        self.id_entrega = id_entrega
        self.fecha = fecha
        self.peso_kg = peso_kg
        self.calidad = calidad.upper()

    def calcular_precio_kg(self):
        """
        Determina el precio por kilogramo según la calidad del café.

        Returns:
            int: Precio por kilogramo.
        """
        if self.calidad == "ALTA":
            return 12000
        elif self.calidad == "MEDIA":
            return 9000
        elif self.calidad == "BAJA":
            return 6000
        else:
            return 0

    def calcular_pago(self):
        """
        Calcula el pago total multiplicando el peso por el precio por kilogramo.

        Returns:
            float: Valor total a pagar.
        """
        precio = self.calcular_precio_kg()
        return self.peso_kg * precio


# ==============================
# Clase Socio
# ==============================

class Socio:
    """
    Representa un socio perteneciente a la asociación.

    Atributos:
        id_socio (int): Identificador único del socio.
        nombre (str): Nombre del socio.
        documento (str): Documento de identificación.
        telefono (str): Número de contacto.
        finca (str): Nombre de la finca.
        entregas (list): Lista de entregas realizadas por el socio.

    Métodos:
        agregar_entrega(entrega): Agrega una entrega a la lista.
        total_entregado(): Calcula el total de kilogramos entregados.
        total_pagado(): Calcula el total de dinero recibido.
    """

    def __init__(self, id_socio, nombre, documento, telefono, finca):
        """
        Inicializa un nuevo socio.
        """
        self.id_socio = id_socio
        self.nombre = nombre
        self.documento = documento
        self.telefono = telefono
        self.finca = finca
        self.entregas = []

    def agregar_entrega(self, entrega):
        """
        Agrega una nueva entrega al socio.

        Args:
            entrega (Entrega): Objeto de tipo Entrega.
        """
        self.entregas.append(entrega)

    def total_entregado(self):
        """
        Calcula la cantidad total de café entregado por el socio.

        Returns:
            float: Total de kilogramos entregados.
        """
        total = 0
        for entrega in self.entregas:
            total += entrega.peso_kg
        return total

    def total_pagado(self):
        """
        Calcula el total de dinero recibido por el socio.

        Returns:
            float: Total pagado.
        """
        total = 0
        for entrega in self.entregas:
            total += entrega.calcular_pago()
        return total


# ==============================
# Clase Asociacion
# ==============================

class Asociacion:
    """
    Representa la asociación de caficultores.

    Atributos:
        nombre (str): Nombre de la asociación.
        socios (list): Lista de socios registrados.

    Métodos:
        registrar_socio(socio): Registra un nuevo socio.
        buscar_socio(id_socio): Busca un socio por su ID.
        generar_reporte_produccion(): Calcula la producción total.
    """

    def __init__(self, nombre):
        """
        Inicializa la asociación con un nombre.
        """
        self.nombre = nombre
        self.socios = []

    def registrar_socio(self, socio):
        """
        Agrega un nuevo socio a la asociación.

        Args:
            socio (Socio): Objeto de tipo Socio.
        """
        self.socios.append(socio)

    def buscar_socio(self, id_socio):
        """
        Busca un socio por su identificador.

        Args:
            id_socio (int): ID del socio a buscar.

        Returns:
            Socio | None: Retorna el socio si existe, de lo contrario None.
        """
        for socio in self.socios:
            if socio.id_socio == id_socio:
                return socio
        return None

    def generar_reporte_produccion(self):
        """
        Calcula la producción total de la asociación
        sumando las entregas de todos los socios.

        Returns:
            float: Total general de kilogramos producidos.
        """
        total_general = 0
        for socio in self.socios:
            total_general += socio.total_entregado()
        return total_general


# ==============================
# Programa principal
# ==============================

if __name__ == "__main__":
    """
    Bloque principal de ejecución del programa.
    Se crean objetos de prueba para simular el funcionamiento del sistema.
    """

    asociacion = Asociacion("Asociación Cafetera La Esperanza")

    socio1 = Socio(1, "Juan Pérez", "123", "300111222", "Finca El Sol")
    socio2 = Socio(2, "María Gómez", "456", "300333444", "Finca La Montaña")

    asociacion.registrar_socio(socio1)
    asociacion.registrar_socio(socio2)

    entrega1 = Entrega(1, "2026-02-01", 100, "ALTA")
    entrega2 = Entrega(2, "2026-02-10", 50, "MEDIA")
    entrega3 = Entrega(3, "2026-02-12", 80, "BAJA")

    socio1.agregar_entrega(entrega1)
    socio1.agregar_entrega(entrega2)
    socio2.agregar_entrega(entrega3)

    print("=== REPORTE INDIVIDUAL ===")
    for socio in asociacion.socios:
        print(f"\nSocio: {socio.nombre}")
        print("Total entregado (kg):", socio.total_entregado())
        print("Total pagado ($):", socio.total_pagado())

    print("\n=== REPORTE GENERAL ===")
    print("Producción total de la asociación (kg):",
          asociacion.generar_reporte_produccion())