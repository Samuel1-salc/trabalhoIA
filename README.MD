# Implementação e Análise do Algoritmo de Busca A* (A-Star)

Este repositório contém a implementação em Python e o relatório técnico do algoritmo de busca de caminho **A***. O projeto demonstra como o algoritmo encontra a rota de menor custo entre dois pontos em um grid bidimensional contendo obstáculos.

## Sobre o Projeto

O objetivo deste projeto é demonstrar o funcionamento do A*, equilibrando eficiência computacional e precisão geométrica. A busca de caminhos (pathfinding) é essencial em áreas como robótica, inteligência artificial para jogos e roteamento de redes.

## Conceitos Fundamentais

Para compreender o funcionamento do A*, definimos os seguintes componentes matemáticos:

* **Grafos e Malhas (Grids):** O ambiente é modelado como um conjunto de nós (coordenadas) interconectados.
* **Função de Custo $g(n)$:** Custo exato do caminho do nó inicial até o nó atual $n$.
* **Função Heurística $h(n)$:** Estimativa do custo do nó $n$ até o destino. Neste projeto, utilizamos a **Distância de Manhattan**:
    $$h(n) = |x_n - x_{destino}| + |y_n - y_{destino}|$$
* **Custo Total Estimado $f(n)$:** Definido pela fórmula $f(n) = g(n) + h(n)$. O algoritmo expande prioritariamente o nó com o menor valor de $f(n)$.

## Metodologia e Tecnologias

* **Linguagem:** Python
* **Estrutura de Dados:** Fila de Prioridade (`heapq`), garantindo extração do menor custo em tempo $O(\log N)$.
* **Modelo de Ambiente:** Matriz bidimensional (Grid) onde:
    * `0`: Caminho livre.
    * `1`: Obstáculo intransponível.

O algoritmo avalia vizinhos ortogonais (cima, baixo, esquerda, direita), calcula os custos e rastreia os nós "pais" para a reconstrução da rota final.

## Experimentos e Testes

O cenário de teste foi configurado em um grid de **5x5**:

* **Partida:** `(0, 0)`
* **Destino:** `(4, 4)`
* **Obstáculos:** Coordenadas `(1, 1)`, `(1, 2)`, `(2, 2)` e `(3, 2)`.

Esses obstáculos foram posicionados para forçar o algoritmo a desviar da rota diagonal direta, testando sua capacidade de contorno.

## Resultados

O algoritmo encontrou com sucesso a rota ideal:

* **Caminho Encontrado:** `[(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3), (4, 4)]`
* **Custo Total:** 8 movimentos.
* **Observação Técnica:** O algoritmo explorou inicialmente a borda inferior, pois a heurística penalizou caminhos que colidiam com o bloco central, evitando a expansão desnecessária de nós inúteis.

## Conclusão

A implementação validou a eficácia do A* ao combinar a garantia de caminho mais curto (Dijkstra) com o direcionamento inteligente por heurística (Busca Gulosa). O uso da Fila de Prioridade em Python mostrou-se eficiente para a manipulação da "Lista Aberta" do algoritmo.

---
Desenvolvido para fins de estudo de Inteligência Artificial e Algoritmos de Busca.