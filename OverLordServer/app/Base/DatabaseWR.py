import mysql.connector
from OverLordServer.app.Base import Sql_data
import json


class DatabaseWR:
    def __int__(self, **kwargs):
        super().__init__(**kwargs)

    @staticmethod
    def __sql_connect():
        cursor = None
        while cursor is None:
            try:
                conn = mysql.connector.connect(
                    host=Sql_data.sql_host,
                    user=Sql_data.sql_user,
                    database=Sql_data.sql_database,
                    password=Sql_data.sql_password,
                    port=Sql_data.sql_port
                )
                cursor = conn.cursor()
                return conn, cursor
            except:
                pass


    @staticmethod
    def __sql_close(conn, cursor):
        cursor.close()
        conn.close()

    def get_waiting_voice(self):
        conn, cursor = self.__sql_connect()
        cursor.execute(
            "SELECT * FROM Voice WHERE Status = 'Waiting' ORDER BY id ASC LIMIT 1",
        )
        data = cursor.fetchall()
        self.__sql_close(conn=conn, cursor=cursor)
        if data:
            return data[0]
        else:
            return data

    def get_voice_by_id(self, voice_id):
        conn, cursor = self.__sql_connect()
        cursor.execute(
            "SELECT * FROM Voice WHERE id = %s",
            (voice_id,)
        )
        data = cursor.fetchall()
        self.__sql_close(conn=conn, cursor=cursor)
        if data:
            return data[0]
        else:
            return data

    def executed_voice(self, voice_id):
        conn, cursor = self.__sql_connect()
        cursor.execute(
            "UPDATE Voice SET status = 'Executed' WHERE id = %s",
            (voice_id,)
        )
        conn.commit()
        self.__sql_close(conn=conn, cursor=cursor)
        return "executed"

    def deny_voice(self, voice_id):
        conn, cursor = self.__sql_connect()
        cursor.execute(
            "UPDATE Voice SET status = 'Deny' WHERE id = %s",
            (voice_id,)
        )
        conn.commit()
        self.__sql_close(conn=conn, cursor=cursor)
        return "deny"

    def add_command(self, sql_id, command):
        conn, cursor = self.__sql_connect()
        command[1] = json.dumps(eval(command[1]))
        cursor.execute(
            f"UPDATE Voice SET command = %s, args = '{command[1]}' WHERE id = %s",
            (command[0], sql_id)
        )
        conn.commit()
        self.__sql_close(conn, cursor)
