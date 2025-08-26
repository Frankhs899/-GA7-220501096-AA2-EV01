from dataclasses import dataclass
from typing import Optional


@dataclass
class Usuario:
    id: Optional[int]
    nombre: str
    correo: str
    edad: int

    @staticmethod
    def from_row(row: dict) -> "Usuario":
        return Usuario(
            id=row.get("id"),
            nombre=row["nombre"],
            correo=row["correo"],
            edad=row["edad"],
        )
