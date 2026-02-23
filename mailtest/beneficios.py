class beneficios():
    def __init__(self, nombre, costo):
        self.nombre = nombre
        self.costo = costo

    def __str__(self):
        return f"{self.nombre} (Costo: {self.costo} coins)"


class cambiarFecha(beneficios):
    def __init__(self, nombre="Cambiar Fecha de Entrega", costo=50):
        super().__init__(nombre, costo)
        self.descripcion = "Permite extender la fecha de entrega de una tarea"


class puntosExtra(beneficios):
    def __init__(self, nombre="Puntos Extra", costo=30):
        super().__init__(nombre, costo)
        self.descripcion = "Suma puntos adicionales a una evaluación"


class tutorias(beneficios):
    def __init__(self, nombre="Tutoría Personalizada", costo=40):
        super().__init__(nombre, costo)
        self.descripcion = "Sesión de tutoría individual con el profesor"


class excusaAusencia(beneficios):
    def __init__(self, nombre="Excusa de Ausencia", costo=25):
        super().__init__(nombre, costo)
        self.descripcion = "Justifica una ausencia sin penalización"


class reentrega(beneficios):
    def __init__(self, nombre="Opción de Reentrega", costo=35):
        super().__init__(nombre, costo)
        self.descripcion = "Permite rehacer y entregar nuevamente una tarea"


class saltoTema(beneficios):
    def __init__(self, nombre="Salto de Tema en Examen", costo=60):
        super().__init__(nombre, costo)
        self.descripcion = "Omite un tema del examen"


class materialExtra(beneficios):
    def __init__(self, nombre="Material de Estudio Extra", costo=20):
        super().__init__(nombre, costo)
        self.descripcion = "Acceso a material adicional y ejercicios resueltos"