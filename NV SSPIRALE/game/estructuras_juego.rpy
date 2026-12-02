# ============================================================
# SSPIRALE - Estructuras de datos de juego
# Matriz bidimensional + árbol binario de deducción
# ============================================================

init -2 python:
    class MatrizEvidencias(object):
        """Matriz 2D que organiza los objetos examinados en la maleta."""
        def __init__(self, filas):
            if not filas or not all(isinstance(fila, (list, tuple)) for fila in filas):
                raise ValueError("La matriz debe contener filas.")
            ancho = len(filas[0])
            if ancho == 0 or any(len(fila) != ancho for fila in filas):
                raise ValueError("Todas las filas deben tener el mismo tamaño.")
            self.datos = [list(fila) for fila in filas]
            self.filas = len(self.datos)
            self.columnas = ancho

        def obtener(self, fila, columna):
            if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
                raise IndexError("Posición fuera de la matriz de evidencias.")
            return self.datos[fila][columna]

        def colocar(self, fila, columna, evidencia):
            if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
                raise IndexError("Posición fuera de la matriz de evidencias.")
            self.datos[fila][columna] = evidencia

        def recorrer(self):
            return [elemento for fila in self.datos for elemento in fila if elemento is not None]


    class NodoDecision(object):
        """Nodo de un árbol binario: una respuesta conduce a sí o no."""
        def __init__(self, pregunta, opcion_si=None, rama_si=None, rama_no=None, resultado=None):
            self.pregunta = pregunta
            self.opcion_si = opcion_si
            self.rama_si = rama_si
            self.rama_no = rama_no
            self.resultado = resultado


    class ArbolDeduccion(object):
        """Evalúa una respuesta recorriendo un árbol binario de decisiones."""
        def __init__(self, raiz):
            self.raiz = raiz

        def evaluar(self, respuesta):
            actual = self.raiz
            while actual is not None and actual.resultado is None:
                if respuesta == actual.opcion_si:
                    actual = actual.rama_si
                else:
                    actual = actual.rama_no
            if actual is None:
                return "sin_conclusion"
            return actual.resultado

        def contar_nodos(self):
            def contar(nodo):
                if nodo is None:
                    return 0
                return 1 + contar(nodo.rama_si) + contar(nodo.rama_no)
            return contar(self.raiz)
