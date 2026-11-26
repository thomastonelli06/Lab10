from UI.alert import AlertManager
from database.DB_connect import DBConnect

class DAO:
    pass
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_collegamenti(soglia):
        result = []
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        query =  """
        SELECT LEAST(b.id_filiale_origine, b.id_filiale_destinazione) AS id_filiale_1,
               GREATEST(b.id_filiale_origine, b.id_filiale_destinazione) AS id_filiale_2,
               AVG(b.importo) AS importo_medio
        FROM bonifico b
        WHERE b.id_filiale_origine <> b.id_filiale_destinazione
        GROUP BY id_filiale_1, id_filiale_2
        HAVING AVG(b.importo) >= %s
        """
        cursor = cnx.cursor()
        cursor.execute(query, (soglia,))
        for row in cursor:
            result.append(row)
        cnx.close()

        return result


    @staticmethod
    def get_filiali():
        result = []
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        query = """
                SELECT id FROM filiale;
                """
        cursor = cnx.cursor()
        cursor.execute(query)
        for row in cursor:
            result.append(row[0])
        cnx.close()

        return result


