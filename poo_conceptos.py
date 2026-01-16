"""
Tarea: Aplicación de Conceptos de POO en Python
Autor: MAYRA MICHELLE MORAN MEDINA
Carrera: TECNOLOGIAS DE LA INFORMACION
Nivel: SEGUNDO SEMESTRE
Correo: MM.MORANM@UEA.EDU.EC

Descripción:
Este programa demuestra los conceptos fundamentales de la
Programación Orientada a Objetos (POO):
- Definición de clase
- Definición de objeto
- Herencia
- Encapsulación
- Polimorfismo
"""

# -------------------------------------------------
# CLASE BASE (HERENCIA)
# -------------------------------------------------
class Empleado:
    def __init__(self, nombre, salario):
        # Encapsulación: atributos protegidos
        self._nombre = nombre
        self._salario = salario

    def mostrar_datos(self):
        return f"Empleado: {self._nombre} | Salario: ${self._salario}"

    def calcular_salario(self):
        """
        Método que será sobrescrito (polimorfismo)
        """
        return self._salario


# -------------------------------------------------
# CLASE DERIVADA (HERENCIA + POLIMORFISMO)
# -------------------------------------------------
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, bono):
        super().__init__(nombre, salario)
        self.__bono = bono   # Encapsulación (atributo privado)

    def calcular_salario(self):
        """
        Polimorfismo:
        El salario se calcula de forma diferente
        """
        return self._salario + self.__bono


# -------------------------------------------------
# CLASE DERIVADA (HERENCIA + POLIMORFISMO)
# -------------------------------------------------
class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, horas, pago_hora):
        self.__horas = horas
        self.__pago_hora = pago_hora
        super().__init__(nombre, horas * pago_hora)

    def calcular_salario(self):
        """
        Polimorfismo:
        Cálculo basado en horas trabajadas
        """
        return self.__horas * self.__pago_hora


# -------------------------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------------------------
def main():
    # Creación de objetos (instancias)
    empleado1 = Empleado("Carlos", 500)
    empleado2 = EmpleadoTiempoCompleto("Ana", 700, 150)
    empleado3 = EmpleadoPorHoras("Luis", 40, 10)

    empleados = [empleado1, empleado2, empleado3]

    print("LISTA DE EMPLEADOS Y SALARIOS")
    print("--------------------------------")

    # Polimorfismo en acción
    for empleado in empleados:
        print(empleado.mostrar_datos())
        print(f"Salario total: ${empleado.calcular_salario()}")
        print("--------------------------------")


# EJECUCIÓN DEL PROGRAMA
if __name__ == "__main__":
    main()
