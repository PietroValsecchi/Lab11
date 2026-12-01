from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        cursor.execute(query)
        result = {}
        for row in cursor:
            s = Stazione(**row)
            result[s.id]=s
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM tratta"
        cursor.execute(query)
        result = {}
        stazioni = DAO.get_stazioni()
        for row in cursor:
            t = Tratta(
                id = row["id"],
                id_stazione1 = stazioni[row["id_stazione1"]],
                id_stazione2 = stazioni[row["id_stazione2"]],
                distanza = row["distanza"],
                tipo = row["tipo"],
                durata = row["durata"],
                anno = row["anno"])
            result[t.id] = t
        cursor.close()
        cnx.close()
        return result









