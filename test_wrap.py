from functools import wraps


# Este es nuestro decorador
def mi_decorador(funcion):

    @wraps(funcion)
    def nueva_funcion():
        print("Antes de ejecutar la función")

        funcion()   # aquí llamamos a la función original

        print("Después de ejecutar la función")

    return nueva_funcion


# Usamos el decorador con @
@mi_decorador
def saludar():
    print("Hola mundo")


# Ejecutamos la función
saludar()
