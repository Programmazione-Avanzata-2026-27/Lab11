from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    @staticmethod
    def get_all_stazioni(year):
        """
        Restituisce il dizionario di tutte le stazioni collegate da almeno una tratta fino all'anno specificato.
        :param year: anno massimo da considerare
        """
        conn = DBConnect.get_connection()
        stazioni = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva
                FROM stazione s, tratta t
                WHERE t.anno <= %s and (s.id = t.id_stazione1 or s.id = t.id_stazione2)
                ORDER BY s.nome
                """
        cursor.execute(query, (year,))

        for row in cursor:
            stazioni[row["id"]] = Stazione(**row)

        cursor.close()
        conn.close()
        return stazioni

    @staticmethod
    def get_tratte(stazioni, year):
        """
        Restituisce tutte le tratte tra stazioni fino all'anno specificato.
        :param stazioni: dizionario {stazione_id: Stazione} per associare gli oggetti ai loro id.
        :param year: anno massimo da considerare
        """
        conn = DBConnect.get_connection()
        tratte = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id_stazione1, id_stazione2, distanza, tipo, durata
                FROM tratta
                WHERE anno <= %s
                """
        cursor.execute(query, (year,))

        for row in cursor:
            s1 = stazioni.get(row["id_stazione1"])
            s2 = stazioni.get(row["id_stazione2"])

            if s1 is not None and s2 is not None and (s1, s2) not in tratte:
                tratte[s1, s2] = Tratta(s1, s2, float(row["distanza"]), row["tipo"], row["durata"])

        cursor.close()
        conn.close()
        return tratte
