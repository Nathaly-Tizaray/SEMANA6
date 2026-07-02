class Producto:
    def __init__(self, nombre: str, precio: float, disponible: bool = True):
        self.nombre = nombre
        self.__precio = precio   # Encapsulación
        self.disponible = disponible

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(" El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        return f"Producto: {self.nombre}, Precio: ${self.__precio:.2f}, Disponible: {self.disponible}"
