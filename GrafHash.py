from ElementData import ElementData

class GrafHash:
    class Vertex:
        def __init__(self, key, element: ElementData):
            self.key = key
            self.element = element
            self.edges = {}

        def add_edge(self, vertex, weight=1):
            self.edges[vertex] = weight

        def __str__(self):
            return f"Vertex({self.key}, {self.element})"
        def __repr__(self):
            return f"Vertex(key={self.key}, element={self.element})"

        def __hash__(self):
            return hash(self.key)

        def __eq__(self, other):
            return self.key == other.key

        def __ne__(self, other):
            return not self.__eq__(other)

        def __lt__(self, other):
            return self.key < other.key
        
    def __init__(self):
        self.vertices = {}

    def insert_vertex(self, key, element: ElementData):
        if key not in self.vertices:
            self.vertices[key] = self.Vertex(key, element)

    def get(self, key) -> ElementData:
        return self.vertices[key].element if key in self.vertices else None

    def __contains__(self, key):
        return key in self.vertices

    def __getitem__(self, key):
        return self.get(key)

    def __delitem__(self, key):
        if key in self.vertices:
            del self.vertices[key]

    def __repr__(self):
        return f"GrafHash(vertices={self.vertices})"

    def __len__(self):
        return len(self.vertices)
    
    def __iter__(self):
        return iter(self.vertices)
    
