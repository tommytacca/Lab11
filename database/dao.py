from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_tratte(year):
        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT * FROM tratta WHERE anno <= %s"""
            cursor.execute(query, (year, ))

            for row in cursor:
                tratta = Tratta(row["id"],row["id_stazione1"], row["id_stazione2"],
                                row["distanza"],row["tipo"],row["durata"],row["anno"])
                result.append(tratta)

        except Exception as e:
            print(f"Errore nell'esecuzione della query")
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_all_stazioni():
        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT * FROM stazione"""
            cursor.execute(query)

            for row in cursor:
                station = Stazione(row["id"], row["nome"], row["localita"],
                                row["altitudine"], row["binari"], row["attiva"])
                result.append(station)

        except Exception as e:
            print(f"Errore nell'esecuzione della query")
        finally:
            cursor.close()
            cnx.close()

        return result