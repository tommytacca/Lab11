import networkx as nx
from networkx import bfs_tree

from database.dao import DAO
from model.stazione import Stazione
from model.tratta import Tratta


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni_by_id = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear() # Cancello cosa era presente prima
        self._stazioni_by_id = {s.id: s for s in DAO.get_all_stazioni()}
        tratte = DAO.get_all_tratte(year)

        for tratta in tratte:
            s1 = self._stazioni_by_id.get(tratta.id_stazione1)
            s2 = self._stazioni_by_id.get(tratta.id_stazione2)
            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)
        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        if node not in self.G:
            return 0
        return self.G.degree[node] # La funzione degree calcola quanti vicini ha un singolo nodo

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        raggiungibile_bfs = self.get_reachable_bfs_tree(start)
        raggiungibile_recursive = self.get_reachable_recursive(start)

        if set(raggiungibile_bfs) != set(raggiungibile_recursive):
            return None
        return raggiungibile_bfs

    def get_reachable_bfs_tree(self, start):
        if start not in self.G:
            return []
        tree = nx.bfs_tree(self.G, start)
        return [n for n in tree.nodes() if n != start]

    def get_reachable_recursive(self, start):
        if start not in self.G:
            return []

        visitati = set()
        def _dfs(node):
            visitati.add(node)
            for neighbour in self.G.neighbors(node): # Estrae i vicini di un nodo
                if neighbour not in visitati:
                    _dfs(neighbour) # Se non è visitato ciclo con la ricorsione

        _dfs(start)
        return [n for n in visitati if n != start] # Restituisco i singoli nodi


