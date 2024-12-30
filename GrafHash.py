# -*- coding: utf-8 -*-
import math
import copy
from ElementData import ElementData

class GrafHash:
    """Implementación de un grafo con estructura de mapas de adyacencia."""

    __slots__ = ['__nodes', '__out', '__in']

    class Vertex:
        """
        Representa un vértice que almacena una clave y un valor.
        """
        __slots__ = ('__clau', '__valor')

        def __init__(self, clau, valor):
            self.__clau = clau
            self.__valor = valor

        @property
        def clau(self):
            """Devuelve la clave del vértice."""
            return self.__clau

        @property
        def valor(self):
            """Devuelve el valor del vértice."""
            return self.__valor

        def __str__(self):
            """Devuelve una representación en texto del vértice."""
            return str(self.__valor)

    def __init__(self, ln=[], lv=[], lp=[], digraf=True):
        """
        Crea un grafo no dirigido por defecto o dirigido si digraf=True.
        ln: Lista de claves de vértices a insertar de inicio.
        lv: Lista de tuplas (n1, n2) para aristas.
        lp: Lista de pesos opcionales para las aristas.
        """
        self.__nodes = {}
        self.__out = {}
        self.__in = {} if digraf else self.__out

        for n in ln:
            self.insert_vertex(n)

        if lp == []:
            for v in lv:
                self.insert_edge(v[0], v[1])
        else:
            for vA, pA in zip(lv, lp):
                self.insert_edge(vA[0], vA[1], pA)

    @property
    def nodes(self):
        """Devuelve todos los nodos del grafo en forma de diccionario."""
        return self.__nodes

    @property
    def a_out(self):
        """Devuelve el mapeo de adyacencia de salida."""
        return self.__out

    @property
    def a_in(self):
        """Devuelve el mapeo de adyacencia de entrada."""
        return self.__in

    def __len__(self):
        """Permite usar len() sobre el grafo para obtener el número de vértices."""
        return len(self.__nodes)

    def __str__(self):
        """Retorna una cadena con la estructura del grafo."""
        result = "=============== GRAF ===================\n"
        for clau, adj in self.__out.items():
            result += f"{clau} -> {', '.join(f'{k}({v})' for k, v in adj.items())}\n"
        return result

    def __iter__(self):
        """Permite iterar sobre las claves de los nodos del grafo."""
        return iter(self.__nodes)

    def __repr__(self):
        """Retorna una representación interna del grafo."""
        return f"GrafHash(nodes={repr(self.nodes)}, a_out={repr(self.a_out)}, a_in={repr(self.a_in)})"

    def edges_out(self, x):
        """Itera sobre todos los vecinos de salida del nodo x."""
        return iter(self.__out[x].items())

    def edges_in(self, x):
        """Itera sobre todos los vecinos de entrada del nodo x."""
        return iter(self.__in[x].items())

    def es_digraf(self):
        """Verifica si el grafo es dirigido."""
        return self.__out != self.__in

    def insert_vertex(self, clau, valor: ElementData):
        """
        Inserta un nuevo vértice con la clave 'clau' y valor 'valor'.
        No cambiar el nombre: GrafHash.insert_vertex(key, e: ElementData).
        """
        if not isinstance(valor, ElementData):
            raise TypeError("El valor debe ser de tipo ElementData.")
        if clau in self.__nodes:
            return None
        vertex = self.Vertex(clau, valor)
        self.__nodes[clau] = vertex
        self.__out[clau] = {}
        if self.es_digraf():
            self.__in[clau] = {}
        print("Insertado vértice:", vertex)
        return vertex

    def get(self, clau):
        """
        Devuelve el valor asociado al nodo con clave 'clau'.
        No cambiar el nombre: GrafHash.get(key) -> ElementData
        """
        if clau not in self.__nodes:
            return None
        return self.__nodes[clau].valor

    def __contains__(self, clau):
        """
        Comprueba si el nodo con clave 'clau' existe en el grafo.
        No cambiar el nombre: GrafHash.__contains__(key)
        """
        return clau in self.__nodes

    def __getitem__(self, clau):
        """
        Permite acceder al valor del nodo mediante notación de índice.
        No cambiar el nombre: GrafHash.__getitem__(key)
        """
        return self.get(clau)

    def __delitem__(self, clau):
        """
        Elimina un nodo y sus aristas del grafo.
        No cambiar el nombre: GrafHash.__delitem__(key)
        """
        if clau not in self.__nodes:
            raise KeyError(f"El node {clau} no existe.")
        del self.__nodes[clau]
        claus = []
        for valor in self.__out[clau]:
            claus.append(valor)
        for x in claus:
            self.remove_edge(clau, x)

    def insert_edge(self, n1, n2, pes=1):
        """Crea una arista entre 'n1' y 'n2' con peso opcional 'pes'."""
        if n1 not in self.__nodes or n2 not in self.__nodes:
            return None
        self.__out[n1][n2] = pes
        self.__in[n2][n1] = pes

    def remove_edge(self, n1, n2):
        """Quita la arista existente entre 'n1' y 'n2'."""
        if n1 not in self.__out or n2 not in self.__out[n1]:
            return None
        del self.__out[n1][n2]
        del self.__in[n2][n1]

    def grau_out(self, clau):
        """Devuelve el grado de salida de un nodo."""
        if clau not in self.__out:
            return None
        return len(self.__out[clau])

    def grau_in(self, clau):
        """Devuelve el grado de entrada de un nodo."""
        if not self.es_digraf():
            return len(self.__out[clau])
        if clau not in self.__in:
            return None
        return len(self.__in[clau])

    def camiMesCurt(self, n1, n2):
        """
        Devuelve el camino más corto entre 'n1' y 'n2' usando Dijkstra.
        """
        camino = []
        if n1 in self.__nodes and n2 in self.__nodes:
            dist, predecessor = self.dijkstraAvanzado(n1, n2)
            if n2 in predecessor:
                camino.append(n2)
                nodoActual = n2
                while nodoActual != n1:
                    vecino = predecessor[nodoActual]
                    camino.append(vecino)
                    nodoActual = vecino
            camino.reverse()
        return camino

    def dijkstraAvanzado(self, origen, destino):
        """
        Realiza Dijkstra modificado para encontrar distancias mínimas
        entre 'origen' y 'destino'. Retorna distancias y predecesores.
        """
        dist = {nAux: math.inf for nAux in self.__out}
        dist[origen] = 0
        visitado = {}
        predecessor = {origen: None}
        contador = 0
        while contador < len(self.__nodes):
            actual = self.distanciaMinima(dist, visitado)
            visitado[actual] = True
            contador += 1
            if actual == destino:
                return dist, predecessor
            if actual in self.__out:
                for n2, p2 in self.__out[actual].items():
                    if n2 not in visitado:
                        if dist[actual] + p2 < dist[n2]:
                            dist[n2] = dist[actual] + p2
                            predecessor[n2] = actual
        return dist, predecessor

    def distanciaMinima(self, dist, visitado):
        """
        Localiza el nodo con la menor distancia acumulada
        entre aquellos que aún no se han visitado.
        """
        minimo = math.inf
        resultado = None
        for nodo, distancia in dist.items():
            if nodo not in visitado and distancia < minimo:
                minimo = distancia
                resultado = nodo
        return resultado
    def keys(self):
        """Devuelve las claves de los nodos del grafo."""
        return self.__nodes.keys()

    def grauPesOut(self, clau):
        """Devuelve la suma de pesos de las aristas salientes de un nodo."""
        if clau not in self.__out:
            return None
        return sum(self.__out[clau].values())

    def grauPesIn(self, clau):
        """Devuelve la suma de pesos de las aristas entrantes de un nodo."""
        if not self.es_digraf():
            return self.gradoPesadoOut(clau)
        if clau not in self.__in:
            return None
        return sum(self.__in[clau].values())
