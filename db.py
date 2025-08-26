import mysql.connector
from mysql.connector import errorcode

# Gestionar conexión base de datos
class Database:
    
    def __init__(
        self,
        host: str = "localhost",
        user: str = "root",
        password: str = "",
        database: str = "proyecto_db",
        port: int = 3306,
    ):
        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
            "port": port,
            "autocommit": False,
        }

    # Devolver conexión nueva, usar con with
    def get_connection(self):
        
        class _ConnCtx:
            def __init__(self, cfg):
                self.cfg = cfg
                self.conn = None

            def __enter__(self):
                self.conn = mysql.connector.connect(**self.cfg)
                return self.conn

            def __exit__(self, exc_type, exc, tb):
                try:
                    if exc_type is None:
                        self.conn.commit()
                    else:
                        self.conn.rollback()
                finally:
                    self.conn.close()

        return _ConnCtx(self.config)
