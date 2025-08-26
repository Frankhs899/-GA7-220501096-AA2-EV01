from db import Database
from models import Usuario
from crud import UsuarioCRUD


class App:
    def __init__(self):
        # Credenciales o datos de conexion
        self.db = Database(
            host="localhost",
            user="root",
            password="", # Aqui va contraseña de db
            database="proyecto_db",
            port=3306,
        )
        self.usuarios = UsuarioCRUD(self.db)

    def run_demo(self):
        print("prueba crud usuarios")

        # Crear usuario
        nuevo = Usuario(id=None, nombre="Ana Pérez", correo="ana@example.com", edad=28)
        try:
            nuevo_id = self.usuarios.crear(nuevo)
            print(f"[CREAR] Nuevo usuario id = {nuevo_id}")
        except ValueError as ve:
            print(f"[CREAR] Advertencia: {ve}")

        # Obtener usuaio por id
        u = self.usuarios.obtener_por_id(nuevo_id)
        print(f"[OBTENER] {u}")

        # Actualizar usuarios
        if u:
            u.nombre = "Ana María Pérez"
            u.edad = 29
            if self.usuarios.actualizar(u):
                print("[ACTUALIZAR] OK")

        # Lista usuarios
        print("[LISTAR] Usuarios:")
        for usr in self.usuarios.listar():
            print(f" - {usr}")

        # Eliminar usuarios
        if u and self.usuarios.eliminar(u.id):
            print("[ELIMINAR] OK")


if __name__ == "__main__":
    App().run_demo()
