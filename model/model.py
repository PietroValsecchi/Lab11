import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = DAO.get_stazioni()
        self._tratte = DAO.get_tratte()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        for tratta in self._tratte.values():
            if tratta.anno <= year:
                if tratta.id_stazione1 not in self.G:
                    self.G.add_node(tratta.id_stazione1)
                if tratta.id_stazione2 not in self.G:
                    self.G.add_node(tratta.id_stazione2)
                self.G.add_edge(tratta.id_stazione1, tratta.id_stazione2)
        return self.G


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        lista_stazioni_presenti = []
        for node in self.G.nodes():
            lista_stazioni_presenti.append(node)
        lista_stazioni_presenti.sort(key=lambda x: x.id)
        return lista_stazioni_presenti


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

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

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_interative(start)
        c = self.get_reachable_recursive(start)
        return c

    def get_reachable_bfs_tree(self, start):
        lista = list(nx.bfs_tree(self.G, start).nodes())[1:]
        lista.sort(key=lambda x: x.id)
        return lista


    def get_reachable_interative(self, start):
        visitati = set()
        lista_da_visitare = [start]
        risultato = []

        while lista_da_visitare:
            nodo = lista_da_visitare.pop()
            if nodo not in visitati:
                visitati.add(nodo)
                if nodo != start:
                    risultato.append(nodo)
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati:
                        lista_da_visitare.append(vicino)
        risultato.sort(key=lambda x: x.id)
        return risultato



    def get_reachable_recursive(self, start):
        visitati = set()
        risultato = []
        def ricorsiva(nodo):
            visitati.add(nodo)
            if nodo != start:  #può non essere messo se voglio tenere start nella lista
                risultato.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsiva(vicino)
        ricorsiva(start)
        risultato.sort(key=lambda x: x.id)
        return risultato









