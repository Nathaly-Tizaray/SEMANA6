from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante("La Sazón Galapagueña")

    # Crear productos
    platillo1 = Platillo("Ceviche de camarón", 8.50, 350)
    platillo2 = Platillo("Encocado de pescado", 10.00, 500)
    bebida1 = Bebida("Jugo de guayaba", 3.00, 500)
    bebida2 = Bebida("Agua mineral", 1.50, 600)

    # Agregar productos
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Mostrar menú
    restaurante.mostrar_menu()

if __name__ == "__main__":
    main()
