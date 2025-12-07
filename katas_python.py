"""
Proyecto 3 - Katas Python
Autor: Cristian (ASIR)
"""

from functools import reduce
import math


# ============================================================
# Ejercicio 1
# Escribe una función que reciba una cadena de texto como parámetro
# y devuelva un diccionario con las frecuencias de cada letra en la
# cadena. Los espacios no deben ser considerados.
# ============================================================

def contar_frecuencias_letras(cadena_texto: str) -> dict:
    """Cuenta cuántas veces aparece cada carácter (menos espacios)."""
    diccionario_frecuencias = {}
    for caracter in cadena_texto:
        if caracter == " ":
            continue
        if caracter in diccionario_frecuencias:
            diccionario_frecuencias[caracter] += 1
        else:
            diccionario_frecuencias[caracter] = 1
    return diccionario_frecuencias


# ============================================================
# Ejercicio 2
# Dada una lista de números, obtén una nueva lista con el doble
# de cada valor. Usa la función map().
# ============================================================

def doblar_valores(lista_numeros):
    """Devuelve una lista con cada número multiplicado por 2."""
    return list(map(lambda numero: numero * 2, lista_numeros))


# ============================================================
# Ejercicio 3
# Escribe una función que tome una lista de palabras y una palabra
# objetivo como parámetros. La función debe devolver una lista con
# todas las palabras de la lista original que contengan la palabra
# objetivo.
# ============================================================

def buscar_palabras_con_objetivo(lista_palabras, palabra_objetivo):
    """Devuelve las palabras que contienen la palabra objetivo como subcadena."""
    palabra_objetivo = str(palabra_objetivo)
    return [palabra for palabra in lista_palabras if palabra_objetivo in palabra]


# ============================================================
# Ejercicio 4
# Genera una función que calcule la diferencia entre los valores
# de dos listas. Usa la función map().
# (Se asume que las dos listas tienen la misma longitud)
# ============================================================

def diferencias_entre_listas(lista_uno, lista_dos):
    """Devuelve una lista con la resta elemento a elemento (uno - dos)."""
    return list(map(lambda a, b: a - b, lista_uno, lista_dos))


# ============================================================
# Ejercicio 5
# Escribe una función que tome una lista de números como parámetro
# y un valor opcional nota_aprobado (por defecto 5).
# Calcula la media y devuelve (media, "aprobado"/"suspenso").
# ============================================================

def evaluar_media(lista_notas, nota_aprobado: float = 5.0):
    """Devuelve una tupla (media, estado). Lanza error si la lista está vacía."""
    if not lista_notas:
        raise ValueError("La lista de notas está vacía, no se puede calcular la media.")
    suma_notas = sum(lista_notas)
    cantidad_notas = len(lista_notas)
    media = suma_notas / cantidad_notas
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# ============================================================
# Ejercicio 6
# Escribe una función que calcule el factorial de un número
# de manera recursiva.
# ============================================================

def factorial(numero: int) -> int:
    """Calcula el factorial de forma recursiva. Solo números >= 0."""
    if numero < 0:
        raise ValueError("No se puede calcular el factorial de un número negativo.")
    if numero in (0, 1):
        return 1
    return numero * factorial(numero - 1)


# ============================================================
# Ejercicio 7
# Genera una función que convierta una lista de tuplas a una lista
# de strings. Usa la función map().
# ============================================================

def convertir_tuplas_a_strings(lista_tuplas):
    """Convierte cada tupla en un string; se usa str() directamente."""
    return list(map(lambda tupla: str(tupla), lista_tuplas))


# ============================================================
# Ejercicio 8
# Programa que pide 2 números al usuario e intenta dividirlos.
# Manejar errores de valor no numérico y división entre cero.
# ============================================================

def dividir_numeros_desde_input():
    """Pide dos números por teclado y muestra el resultado de la división."""
    try:
        texto_uno = input("Introduce el primer número: ")
        texto_dos = input("Introduce el segundo número: ")
        numero_uno = float(texto_uno)
        numero_dos = float(texto_dos)
        resultado = numero_uno / numero_dos
    except ValueError:
        print("Error: tienes que escribir números válidos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
    else:
        print(f"División correcta. Resultado: {resultado}")
    finally:
        print("Fin de la operación de división.")


# ============================================================
# Ejercicio 9
# Función que recibe una lista de nombres de mascotas y devuelve
# otra lista excluyendo las mascotas prohibidas en España.
# Usa filter().
# ============================================================

def filtrar_mascotas_permitidas(lista_mascotas):
    """Devuelve la lista de mascotas que NO están en la lista prohibida."""
    mascotas_prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in mascotas_prohibidas, lista_mascotas))


# ============================================================
# Ejercicio 10
# Función que recibe una lista de números y calcula su promedio.
# Si la lista está vacía, lanza una excepción personalizada y la
# maneja adecuadamente.
# ============================================================

class ListaVaciaError(Exception):
    """Error personalizado para listas vacías."""
    pass


def calcular_promedio_lista(lista_numeros):
    """Calcula el promedio de una lista. Lanza ListaVaciaError si está vacía."""
    if not lista_numeros:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(lista_numeros) / len(lista_numeros)


def ejemplo_promedio_con_manejo_error():
    """Ejemplo de uso del promedio con try/except."""
    try:
        numeros = []
        promedio = calcular_promedio_lista(numeros)
        print("Promedio:", promedio)
    except ListaVaciaError as error:
        print("Error al calcular el promedio:", error)


# ============================================================
# Ejercicio 11
# Programa que pide al usuario su edad. Si no es numérico o
# está fuera del rango 0-120, manejar excepciones.
# ============================================================

def pedir_edad_usuario():
    """Pide una edad y valida que sea un entero entre 0 y 120."""
    try:
        texto_edad = input("Introduce tu edad: ")
        edad = int(texto_edad)
        if edad < 0 or edad > 120:
            raise ValueError("La edad no está en un rango lógico (0-120).")
    except ValueError as error:
        print("Error con la edad introducida:", error)
    else:
        print(f"Edad correcta: {edad} años.")


# ============================================================
# Ejercicio 12
# Función que, al recibir una frase, devuelve una lista con la
# longitud de cada palabra. Usa map().
# ============================================================

def longitudes_palabras(frase: str):
    """Devuelve una lista con la longitud de cada palabra de la frase."""
    palabras = frase.split()
    return list(map(len, palabras))


# ============================================================
# Ejercicio 13
# Función que, para un conjunto de caracteres, devuelve una lista
# de tuplas con cada letra en mayúsculas y minúsculas. Sin repetir.
# Usa map().
# ============================================================

def letras_mayus_minus(caracteres):
    """Recibe algo (string, lista, etc.) y devuelve tuplas (MAYUS, minus) únicas."""
    letras_unicas = sorted(set(str(caracteres)))
    letras_unicas = [letra for letra in letras_unicas if letra.strip() != ""]
    return list(map(lambda letra: (letra.upper(), letra.lower()), letras_unicas))


# ============================================================
# Ejercicio 14
# Crea una función que retorne las palabras de una lista que
# comiencen con una letra en específico. Usa filter().
# ============================================================

def palabras_que_empiezan_por(lista_palabras, letra_inicial: str):
    """Filtra palabras que empiezan por una letra concreta (sin distinguir may/min)."""
    letra_inicial = letra_inicial.lower()
    return list(filter(lambda palabra: palabra.lower().startswith(letra_inicial), lista_palabras))


# ============================================================
# Ejercicio 15
# Crea una función lambda que sume 3 a cada número de una lista dada.
# ============================================================

sumar_tres_a_lista = lambda lista_numeros: list(map(lambda numero: numero + 3, lista_numeros))


# ============================================================
# Ejercicio 16
# Función que toma una cadena de texto y un entero n, y devuelve
# una lista de palabras más largas que n. Usa filter().
# ============================================================

def palabras_mas_largas_que(texto: str, n: int):
    """Devuelve palabras con longitud estrictamente mayor que n."""
    palabras = texto.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))


# ============================================================
# Ejercicio 17
# Función que toma una lista de dígitos y devuelve el número
# correspondiente. Usa reduce().
# ============================================================

def convertir_digitos_a_numero(lista_digitos):
    """Convierte [5,7,2] -> 572 usando reduce."""
    if not lista_digitos:
        raise ValueError("La lista de dígitos está vacía.")
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, lista_digitos)


# ============================================================
# Ejercicio 18
# Programa que crea una lista de diccionarios con estudiantes
# (nombre, edad, calificación) y usa filter para extraer a los que
# tienen calificación >= 90.
# ============================================================

def filtrar_estudiantes_nota_alta():
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 88},
        {"nombre": "Marta", "edad": 19, "calificacion": 91},
        {"nombre": "Pedro", "edad": 21, "calificacion": 73},
    ]
    estudiantes_top = list(filter(lambda est: est["calificacion"] >= 90, estudiantes))
    return estudiantes_top


# ============================================================
# Ejercicio 19
# Crea una función lambda que filtre los números impares de una lista.
# ============================================================

filtrar_impares = lambda lista_numeros: list(filter(lambda numero: numero % 2 != 0, lista_numeros))


# ============================================================
# Ejercicio 20
# Para una lista con elementos int y string, obtener una nueva lista
# solo con los int. Usa filter().
# ============================================================

def filtrar_enteros(lista_mixta):
    """Devuelve solo los elementos de tipo int."""
    return list(filter(lambda elemento: isinstance(elemento, int), lista_mixta))


# ============================================================
# Ejercicio 21
# Crea una función que calcule el cubo de un número dado mediante
# una función lambda.
# ============================================================

cubo_lambda = lambda numero: numero ** 3


def calcular_cubo(numero):
    """Envuelve el lambda para dejarlo más claro."""
    return cubo_lambda(numero)


# ============================================================
# Ejercicio 22
# Dada una lista numérica, obtener el producto total. Usa reduce().
# ============================================================

def producto_total(lista_numeros):
    """Devuelve el producto de todos los números de la lista."""
    if not lista_numeros:
        raise ValueError("La lista no puede estar vacía para calcular el producto.")
    return reduce(lambda acumulado, numero: acumulado * numero, lista_numeros)


# ============================================================
# Ejercicio 23
# Concatena una lista de palabras. Usa reduce().
# ============================================================

def concatenar_palabras(lista_palabras):
    """Concatena todas las palabras en un solo string."""
    if not lista_palabras:
        return ""
    return reduce(lambda acumulado, palabra: acumulado + palabra, lista_palabras)


# ============================================================
# Ejercicio 24
# Calcula la diferencia total en los valores de una lista.
# Usa reduce().
# (Se interpreta como resta secuencial: a - b - c - d ...)
# ============================================================

def diferencia_total(lista_numeros):
    """Resta los valores de la lista de forma secuencial."""
    if not lista_numeros:
        raise ValueError("La lista está vacía, no se puede calcular la diferencia.")
    return reduce(lambda acumulado, numero: acumulado - numero, lista_numeros[1:], lista_numeros[0])


# ============================================================
# Ejercicio 25
# Crea una función que cuente el número de caracteres en una
# cadena de texto dada.
# ============================================================

def contar_caracteres(cadena_texto: str) -> int:
    """Devuelve la longitud de la cadena."""
    return len(cadena_texto)


# ============================================================
# Ejercicio 26
# Crea una función lambda que calcule el resto de la división entre
# dos números dados.
# ============================================================

resto_lambda = lambda dividendo, divisor: dividendo % divisor


# ============================================================
# Ejercicio 27
# Crea una función que calcule el promedio de una lista de números.
# ============================================================

def promedio_numeros(lista_numeros):
    """Devuelve el promedio de una lista de números."""
    if not lista_numeros:
        raise ValueError("La lista está vacía, no se puede calcular el promedio.")
    return sum(lista_numeros) / len(lista_numeros)


# ============================================================
# Ejercicio 28
# Crea una función que busque y devuelva el primer elemento duplicado
# en una lista dada.
# ============================================================

def primer_elemento_duplicado(lista_elementos):
    """Devuelve el primer elemento que aparece dos veces. Si no hay, devuelve None."""
    vistos = set()
    for elemento in lista_elementos:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


# ============================================================
# Ejercicio 29
# Crea una función que convierta una variable en string y enmascare
# todos los caracteres con '#' excepto los últimos cuatro.
# ============================================================

def enmascarar_valor(valor):
    """Convierte a string y oculta todo menos los últimos 4 caracteres."""
    texto = str(valor)
    if len(texto) <= 4:
        return texto
    parte_oculta = "#" * (len(texto) - 4)
    parte_visible = texto[-4:]
    return parte_oculta + parte_visible


# ============================================================
# Ejercicio 30
# Crea una función que determine si dos palabras son anagramas.
# ============================================================

def son_anagramas(palabra_uno: str, palabra_dos: str) -> bool:
    """Comprueba si dos palabras/phrases son anagramas (ignora espacios y mayúsculas)."""
    limpia_uno = palabra_uno.replace(" ", "").lower()
    limpia_dos = palabra_dos.replace(" ", "").lower()
    return sorted(limpia_uno) == sorted(limpia_dos)


# ============================================================
# Ejercicio 31
# Función que pide lista de nombres y luego un nombre a buscar.
# Si está, mensaje de encontrado; si no, lanza excepción.
# ============================================================

def buscar_nombre_en_lista_interactivo():
    """Pide una lista de nombres y luego uno a buscar; lanza error si no está."""
    try:
        texto_nombres = input("Introduce nombres separados por comas: ")
        lista_nombres = [nombre.strip() for nombre in texto_nombres.split(",") if nombre.strip()]
        nombre_buscar = input("Introduce el nombre a buscar: ").strip()
        if nombre_buscar in lista_nombres:
            print(f"El nombre '{nombre_buscar}' SÍ está en la lista.")
        else:
            raise ValueError(f"El nombre '{nombre_buscar}' NO está en la lista.")
    except ValueError as error:
        print("Error de búsqueda:", error)


# ============================================================
# Ejercicio 32
# Función que toma un nombre completo y una lista de empleados
# (con su puesto) y devuelve el puesto si está, si no, mensaje de
# que no trabaja aquí.
# ============================================================

def buscar_puesto_empleado(nombre_completo, lista_empleados):
    """
    Lista de empleados esperada como lista de diccionarios:
    [{"nombre": "...", "puesto": "..."}, ...]
    """
    for empleado in lista_empleados:
        if empleado.get("nombre") == nombre_completo:
            return empleado.get("puesto")
    return "La persona no trabaja aquí."


# ============================================================
# Ejercicio 33
# Crea una función lambda que sume elementos correspondientes
# de dos listas dadas.
# ============================================================

sumar_listas_correspondientes = lambda lista_uno, lista_dos: [
    a + b for a, b in zip(lista_uno, lista_dos)
]


# ============================================================
# Ejercicio 34
# Clase Arbol con tronco y ramas. Métodos:
# - crecer_tronco
# - nueva_rama
# - crecer_ramas
# - quitar_rama
# - info_arbol
# ============================================================

class Arbol:
    def __init__(self):
        self.longitud_tronco = 1
        self.lista_ramas = []

    def crecer_tronco(self):
        self.longitud_tronco += 1

    def nueva_rama(self):
        self.lista_ramas.append(1)

    def crecer_ramas(self):
        self.lista_ramas = [longitud + 1 for longitud in self.lista_ramas]

    def quitar_rama(self, indice):
        if 0 <= indice < len(self.lista_ramas):
            self.lista_ramas.pop(indice)
        else:
            raise IndexError("No existe rama en esa posición.")

    def info_arbol(self):
        return {
            "longitud_tronco": self.longitud_tronco,
            "numero_ramas": len(self.lista_ramas),
            "longitudes_ramas": list(self.lista_ramas),
        }


def ejemplo_uso_arbol():
    arbol = Arbol()
    arbol.crecer_tronco()
    arbol.nueva_rama()
    arbol.crecer_ramas()
    arbol.nueva_rama()
    arbol.nueva_rama()
    arbol.quitar_rama(2)
    return arbol.info_arbol()


# ============================================================
# Ejercicio 35
# Clase UsuarioBanco con:
# - nombre
# - saldo
# - tiene_cuenta_corriente (True/False)
# Métodos:
# - retirar_dinero
# - transferir_dinero
# - agregar_dinero
# ============================================================

class UsuarioBanco:
    def __init__(self, nombre: str, saldo_inicial: float, tiene_cuenta_corriente: bool):
        self.nombre = nombre
        self.saldo = float(saldo_inicial)
        self.tiene_cuenta_corriente = tiene_cuenta_corriente

    def retirar_dinero(self, cantidad: float):
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar debe ser positiva.")
        if cantidad > self.saldo:
            raise ValueError("No hay saldo suficiente para retirar.")
        self.saldo -= cantidad

    def agregar_dinero(self, cantidad: float):
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser positiva.")
        self.saldo += cantidad

    def transferir_dinero(self, otro_usuario: "UsuarioBanco", cantidad: float):
        if not self.tiene_cuenta_corriente or not otro_usuario.tiene_cuenta_corriente:
            raise ValueError("Ambos usuarios deben tener cuenta corriente para transferir.")
        self.retirar_dinero(cantidad)
        otro_usuario.agregar_dinero(cantidad)


def ejemplo_uso_usuarios_banco():
    usuario_alicia = UsuarioBanco("Alicia", 100, True)
    usuario_bob = UsuarioBanco("Bob", 50, True)

    usuario_bob.agregar_dinero(20)

    usuario_bob.transferir_dinero(usuario_alicia, 70)

    usuario_alicia.retirar_dinero(50)

    return usuario_alicia.saldo, usuario_bob.saldo


# ============================================================
# Ejercicio 36
# Función procesar_texto que según la opción:
# - "contar": devuelve diccionario de frecuencias de palabras
# - "reemplazar": sustituye palabra_original por palabra_nueva
# - "eliminar": quita una palabra del texto
# ============================================================

def contar_palabras(texto: str):
    """Cuenta cuántas veces aparece cada palabra (separadas por espacio)."""
    diccionario_palabras = {}
    for palabra in texto.split():
        palabra_limpia = palabra.strip(",.?!¡¿;:").lower()
        if palabra_limpia:
            diccionario_palabras[palabra_limpia] = diccionario_palabras.get(palabra_limpia, 0) + 1
    return diccionario_palabras


def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str):
    """Reemplaza palabra_original por palabra_nueva en todo el texto."""
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto: str, palabra_eliminar: str):
    """Elimina todas las apariciones exactas de palabra_eliminar (a nivel de split)."""
    palabras = texto.split()
    palabras_filtradas = [palabra for palabra in palabras if palabra != palabra_eliminar]
    return " ".join(palabras_filtradas)


def procesar_texto(texto: str, opcion: str, *args):
    """Procesa el texto según la opción."""
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Para 'reemplazar' se necesitan palabra_original y palabra_nueva.")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Para 'eliminar' se necesita la palabra a eliminar.")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opción no reconocida. Usa 'contar', 'reemplazar' o 'eliminar'.")


# ============================================================
# Ejercicio 37
# Programa que indica si es de noche, día o tarde según la hora
# proporcionada por el usuario.
# (Se definen rangos simples:
#  - Noche: 0-5 y 21-23
#  - Día: 6-14
#  - Tarde: 15-20)
# ============================================================

def momento_del_dia(hora: int) -> str:
    """Devuelve 'noche', 'día' o 'tarde' según la hora 0-23."""
    if hora < 0 or hora > 23:
        raise ValueError("La hora debe estar entre 0 y 23.")
    if 0 <= hora <= 5 or 21 <= hora <= 23:
        return "noche"
    elif 6 <= hora <= 14:
        return "día"
    else:
        return "tarde"


def pedir_hora_y_mostrar_momento():
    """Pide una hora y muestra si es día, tarde o noche."""
    texto_hora = input("Introduce una hora (0-23): ")
    try:
        hora = int(texto_hora)
        print("Es:", momento_del_dia(hora))
    except ValueError as error:
        print("Error con la hora introducida:", error)


# ============================================================
# Ejercicio 38
# Programa que determina calificación en texto según nota numérica:
# 0 - 69: insuficiente
# 70 - 79: bien
# 80 - 89: muy bien
# 90 - 100: excelente
# ============================================================

def calificacion_en_texto(nota: int) -> str:
    """Devuelve la calificación en texto según la nota."""
    if nota < 0 or nota > 100:
        raise ValueError("La nota debe estar entre 0 y 100.")
    if nota <= 69:
        return "insuficiente"
    elif nota <= 79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"


# ============================================================
# Ejercicio 39
# Función que tome figura ("rectangulo", "circulo" o "triangulo")
# y datos (tupla con lo necesario) y devuelva el área.
# ============================================================

def calcular_area(figura: str, datos: tuple) -> float:
    figura = figura.lower()
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        (radio,) = datos
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError("Figura no soportada. Usa 'rectangulo', 'circulo' o 'triangulo'.")


# ============================================================
# Ejercicio 40
# Programa que calcula el monto final de una compra aplicando un
# posible cupón de descuento.
# ============================================================

def calcular_compra_con_descuento():
    """Pide precio y cupón y muestra el precio final."""
    try:
        texto_precio = input("Introduce el precio original del artículo: ")
        precio_original = float(texto_precio)
        if precio_original < 0:
            raise ValueError("El precio no puede ser negativo.")

        respuesta_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
        descuento = 0.0

        if respuesta_cupon in ("sí", "si"):
            texto_descuento = input("Introduce el valor del cupón (por ejemplo 10 para 10%): ")
            descuento = float(texto_descuento)
            if descuento <= 0:
                print("Cupón no válido, no se aplicará descuento.")
                descuento = 0.0

        if descuento > 0:
            cantidad_descuento = precio_original * (descuento / 100)
            precio_final = precio_original - cantidad_descuento
        else:
            precio_final = precio_original

        print(f"Precio final de la compra: {precio_final:.2f} unidades monetarias.")
    except ValueError as error:
        print("Error en los datos introducidos:", error)


# ============================================================
# Zona de pruebas rápidas (no interactiva)
# ============================================================

if __name__ == "__main__":
    print("Prueba rápida de algunas funciones (sin inputs de usuario):")
    print("Ej1 contar_frecuencias_letras('hola hola') ->", contar_frecuencias_letras("hola hola"))
    print("Ej2 doblar_valores([1, 2, 3]) ->", doblar_valores([1, 2, 3]))
    print("Ej5 evaluar_media([4, 6, 8]) ->", evaluar_media([4, 6, 8]))
    print("Ej6 factorial(5) ->", factorial(5))
    print("Ej17 convertir_digitos_a_numero([5, 7, 2]) ->", convertir_digitos_a_numero([5, 7, 2]))
    print("Ej29 enmascarar_valor('123456789') ->", enmascarar_valor("123456789"))
    print("Ej34 ejemplo_uso_arbol() ->", ejemplo_uso_arbol())
    print("Ej35 ejemplo_uso_usuarios_banco() ->", ejemplo_uso_usuarios_banco())
