import heapq

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0 # Custo do início até aqui
        self.h = 0 # Heurística (estimativa até o fim)
        self.f = 0 # Custo total (g + h)

    def __eq__(self, other):
        return self.position == other.position

    def __lt__(self, other):
        return self.f < other.f

def heuristic_manhattan(pos1, pos2):
    """Calcula a distância de Manhattan entre dois pontos."""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def a_star(grid, start, end):
    """
    Executa o algoritmo A* em um grid 2D.
    0 = Caminho livre, 1 = Obstáculo.
    """
    start_node = Node(start)
    end_node = Node(end)

    open_list = []
    closed_set = set()

    # Adiciona o nó inicial na fila de prioridade
    heapq.heappush(open_list, start_node)

    # Movimentos permitidos: Cima, Baixo, Esquerda, Direita
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    while open_list:
        # Pega o nó com o menor f(n)
        current_node = heapq.heappop(open_list)

        # Chegamos ao destino?
        if current_node == end_node:
            path = []
            current = current_node
            while current is not None:
                path.append(current.position)
                current = current.parent
            return path[::-1] # Retorna o caminho do início ao fim

        closed_set.add(current_node.position)

        # Explora os vizinhos
        for direction in directions:
            neighbor_pos = (current_node.position[0] + direction[0], 
                            current_node.position[1] + direction[1])

            # Verifica se está dentro dos limites do grid
            if (neighbor_pos[0] < 0 or neighbor_pos[0] >= len(grid) or 
                neighbor_pos[1] < 0 or neighbor_pos[1] >= len(grid[0])):
                continue

            # Verifica se é um obstáculo ou já foi avaliado
            if grid[neighbor_pos[0]][neighbor_pos[1]] == 1 or neighbor_pos in closed_set:
                continue

            # Cria o nó vizinho
            neighbor_node = Node(neighbor_pos, current_node)
            neighbor_node.g = current_node.g + 1
            neighbor_node.h = heuristic_manhattan(neighbor_pos, end_node.position)
            neighbor_node.f = neighbor_node.g + neighbor_node.h

            # Verifica se este vizinho já está na open_list com um caminho melhor
            if any(open_node.position == neighbor_pos and open_node.g <= neighbor_node.g for open_node in open_list):
                continue

            heapq.heappush(open_list, neighbor_node)

    return None # Retorna None se não houver caminho

# ==========================================
# TESTE / EXPERIMENTO
# ==========================================
if __name__ == "__main__":
    # 0 representa caminho limpo, 1 representa obstáculo
    maze = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0]
    ]

    start_point = (0, 0)
    end_point = (4, 4)

    print("Calculando rota com A*...")
    optimal_path = a_star(maze, start_point, end_point)

    if optimal_path:
        print(f"Caminho encontrado ({len(optimal_path)-1} passos):")
        print(optimal_path)
        
        # Visualização no terminal
        print("\nVisualização do Grid (X = Caminho, # = Parede, . = Livre):")
        for i in range(len(maze)):
            row_str = ""
            for j in range(len(maze[0])):
                if (i, j) in optimal_path:
                    row_str += " X "
                elif maze[i][j] == 1:
                    row_str += " # "
                else:
                    row_str += " . "
            print(row_str)
    else:
        print("Nenhum caminho foi encontrado!")