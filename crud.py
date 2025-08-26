from typing import Optional, List
import mysql.connector
from mysql.connector import errorcode, Error

from db import Database
from models import Usuario


class UsuarioCRUD:
    def __init__(self, db: Database):
        self.db = db

    def crear(self, usuario: Usuario) -> int:
        sql = "INSERT INTO usuarios (nombre, correo, edad) VALUES (%s, %s, %s)"
        params = (usuario.nombre, usuario.correo, usuario.edad)
        try:
            with self.db.get_connection() as conn:
                cur = conn.cursor()
                cur.execute(sql, params)
                return cur.lastrowid
        except mysql.connector.IntegrityError as e:
            if e.errno == errorcode.ER_DUP_ENTRY:
                raise ValueError(f"El correo '{usuario.correo}' ya existe.") from e
            raise
        except Error as e:
            raise RuntimeError(f"Error al crear usuario: {e}") from e

    def obtener_por_id(self, id_usuario: int) -> Optional[Usuario]:
        sql = "SELECT id, nombre, correo, edad FROM usuarios WHERE id = %s"
        try:
            with self.db.get_connection() as conn:
                cur = conn.cursor(dictionary=True)
                cur.execute(sql, (id_usuario,))
                row = cur.fetchone()
                return Usuario.from_row(row) if row else None
        except Error as e:
            raise RuntimeError(f"Error al obtener usuario: {e}") from e

    def listar(self) -> List[Usuario]:
        sql = "SELECT id, nombre, correo, edad FROM usuarios ORDER BY id"
        try:
            with self.db.get_connection() as conn:
                cur = conn.cursor(dictionary=True)
                cur.execute(sql)
                rows = cur.fetchall()
                return [Usuario.from_row(r) for r in rows]
        except Error as e:
            raise RuntimeError(f"Error al listar usuarios: {e}") from e

    def actualizar(self, usuario: Usuario) -> bool:
        if usuario.id is None:
            raise ValueError("El usuario debe tener 'id' para actualizar.")

        sql = """
        UPDATE usuarios
        SET nombre = %s, correo = %s, edad = %s
        WHERE id = %s
        """
        params = (usuario.nombre, usuario.correo, usuario.edad, usuario.id)
        try:
            with self.db.get_connection() as conn:
                cur = conn.cursor()
                cur.execute(sql, params)
                return cur.rowcount > 0
        except mysql.connector.IntegrityError as e:
            if e.errno == errorcode.ER_DUP_ENTRY:
                raise ValueError(f"El correo '{usuario.correo}' ya existe.") from e
            raise
        except Error as e:
            raise RuntimeError(f"Error al actualizar usuario: {e}") from e

    def eliminar(self, id_usuario: int) -> bool:
        sql = "DELETE FROM usuarios WHERE id = %s"
        try:
            with self.db.get_connection() as conn:
                cur = conn.cursor()
                cur.execute(sql, (id_usuario,))
                return cur.rowcount > 0
        except Error as e:
            raise RuntimeError(f"Error al eliminar usuario: {e}") from e
