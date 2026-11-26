import flet as ft
from six import integer_types

from UI import alert
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        soglia = float(self._view.importo_medio_minimo.value)
        numero_filiali = self._model.get_num_nodes()
        numero_collegamenti = self._model.get_num_edges()
        if soglia is None:
            return alert

        grafo = self._model.costruisci_grafo(soglia)
        self._view.lista_visualizzazione.clear()
        self._view.lista_visualizzazione.append(ft.Text(f"numero filiali {numero_filiali}"))
        self._view.lista_visualizzazione.append(ft.Text(f"numero di collegamenti {numero_collegamenti}"))
        for id1, id2, importo in grafo.items():
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{id1} - {id2}: {importo:.2f} €"))

            self._view.update()
