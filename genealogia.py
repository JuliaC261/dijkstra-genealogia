import heapq

class Grafo:
    def __init__(self):
        self.grafo = {}

    def adicionar_aresta(self, pessoa1, pessoa2, grau):
        if pessoa1 not in self.grafo:
            self.grafo[pessoa1] = []
        if pessoa2 not in self.grafo:
            self.grafo[pessoa2] = []
        
        self.grafo[pessoa1].append((pessoa2, grau))
        self.grafo[pessoa2].append((pessoa1, grau))

    def dijkstra(self, origem, destino):
        fila = [(0, origem, [])] 
        visitados = set()

        while fila:
            grau_atual, atual, caminho = heapq.heappop(fila)

            if atual in visitados:
                continue
            visitados.add(atual)

            caminho = caminho + [atual]

            if atual == destino:
                return grau_atual, caminho

            for vizinho, peso in self.grafo.get(atual, []):
                if vizinho not in visitados:
                    heapq.heappush(fila, (grau_atual + peso, vizinho, caminho))

        return float('inf'), []

def main():
    grafo = Grafo()

    print("Cadastro do grafo genealógico:")
    num_arestas = int(input("Digite o número de relações (arestas): "))

    for _ in range(num_arestas):
        pessoa1 = input("Pessoa 1: ")
        pessoa2 = input("Pessoa 2: ")
        grau = int(input(f"Grau de parentesco entre {pessoa1} e {pessoa2} (ex: pai-filho = 1, tio-sobrinho = 2): "))
        grafo.adicionar_aresta(pessoa1, pessoa2, grau)

    origem = input("Digite o nome da pessoa de origem: ")
    destino = input("Digite o nome da pessoa de destino: ")

    grau, caminho = grafo.dijkstra(origem, destino)

    if grau == float('inf'):
        print(f"Não existe caminho de parentesco entre {origem} e {destino}.")
    else:
        print(f"\nMenor grau de parentesco entre {origem} e {destino}: {grau}")
        print("Caminho de parentesco:", " -> ".join(caminho))

if __name__ == "__main__":
    main()
