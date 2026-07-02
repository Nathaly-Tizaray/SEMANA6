**Restaurante App**
 ## Autor
Nathaly Lisbeth Tinizaray Abad

 ## Descripción del sistema
Este proyecto corresponde a un sistema de gestión de productos de un restaurante, desarrollado en Python utilizando Programación Orientada a Objetos (POO).
El sistema permite registrar platillos y bebidas, aplicando los principios de herencia, encapsulación y polimorfismo.

###Estructura del proyecto###


restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase padre Producto
│   ├── platillo.py      # Clase hija Platillo
│   └── bebida.py        # Clase hija Bebida
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase Restaurante (servicio)
│
└── main.py              # Punto de arranque del programa



**Clases principales**
```
## Producto  
Clase padre que representa un producto general del restaurante.

Atributos: nombre, __precio (encapsulado), disponible.

Métodos: obtener_precio(), cambiar_precio(), mostrar_informacion().

## Platillo  
Clase hija que hereda de Producto.

Atributo propio: calorias.

Sobrescribe mostrar_informacion() para mostrar detalles del platillo.

## Bebida  
Clase hija que hereda de Producto.

Atributo propio: volumen_ml.

Sobrescribe mostrar_informacion() para mostrar detalles de la bebida.

# Restaurante  
Clase de servicio que administra una lista de productos.

Métodos: agregar_producto(), mostrar_menu().

**Principios de POO aplicados**

## Herencia: Platillo y Bebida heredan de Producto.

## Encapsulación: El atributo __precio está protegido y se accede mediante métodos.

## Polimorfismo: mostrar_informacion() se comporta distinto según el tipo de producto.

## Modularidad: Cada clase está en su propio archivo.



# Ejemplo de ejecució 

Al ejecutar main.py, se obtiene:
Menú del Restaurante La Sazón Galapagueña
 Platillo: Ceviche de camarón, Precio: $8.50, Calorías: 350, Disponible: True
 Platillo: Encocado de pescado, Precio: $10.00, Calorías: 500, Disponible: True
Bebida: Jugo de guayaba, Precio: $3.00, Volumen: 500ml, Disponible: True
 Bebida: Agua mineral, Precio: $1.50, Volumen: 600ml, Disponible: True


#Reflexión
La modularización del sistema permite:

Separar responsabilidades en diferentes archivos.

Reutilizar código mediante herencia.

Proteger datos internos con encapsulación.

Adaptar el comportamiento de métodos con polimorfismo.

Esto facilita la escalabilidad y mantenibilidad del proyecto, asegurando que se pueda extender fácilmente con nuevos tipos de productos o funcionalidades.

