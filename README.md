# PG2_PARCIAL3
# Mary_Villca_pg2_tecba

Librería básica en Python desarrollada como parte del **Parcial 3 de Programación II (TECBA)**.  
Incluye validadores de datos personales y de contacto, además de una clase `Persona` que implementa el patrón de diseño **Builder**.

---

# Instalación

La librería se encuentra publicada en **TestPyPI**. Para instalarla, utiliza:

```bash
pip install -i https://test.pypi.org/simple/ nombre-apellido-pg2-tecba==0.0.1
📂 Estructura del proyecto
arduino
Copiar código
pg2_parcial3/
│── src/
│   └── nombre_apellido_pg2_tecba/
│       ├── __init__.py
│       ├── core.py
│       └── validators.py
│── .gitignore
│── requirements.txt
│── setup.py
│── setup.cfg
│── pyproject.toml
│── README.md
```
# Módulos

## validators
Contiene las clases para validar distintos tipos de datos:

ValidadorBase

validar_solo_numeros(valor: str) -> bool

validar_solo_letras(valor: str) -> bool

validar_alfanumerico(valor: str) -> bool

ValidadorDatosPersonales (hereda de ValidadorBase)

validar_edad(edad: int) -> bool

validar_nombre(nombre: str) -> bool

validar_documento_identidad(doc: str) -> bool

ValidadorDatosContacto (hereda de ValidadorBase)

validar_email(email: str) -> bool

validar_celular(celular: str) -> bool

validar_direccion(direccion: str) -> bool


## core
Contiene la clase principal:

Persona (con patrón Builder)

con_nombre(nombre: str)

con_edad(edad: int)

con_documento(documento: str)

con_email(email: str)

con_celular(celular: str)

con_direccion(direccion: str)

build() -> dict


Ejemplo de uso
python
Copiar código
from nombre_apellido_pg2_tecba import Persona

# Crear un objeto Persona utilizando el patrón Builder
persona = (
    Persona()
    .con_nombre("Carlos")
    .con_edad(25)
    .con_documento("ABC12345")
    .con_email("carlos@example.com")
    .con_celular("71234567")
    .con_direccion("Av. Siempre Viva 123")
    .build()
)

print(persona)
Salida esperada:

python
Copiar código
{
    "nombre": "Carlos",
    "edad": 25,
    "documento": "ABC12345",
    "email": "carlos@example.com",
    "celular": "71234567",
    "direccion": "Av. Siempre Viva 123"
}
## Publicación en TestPyPI
Generar el paquete de distribución:

bash
Copiar código
python3 -m build
Subirlo a TestPyPI:

bash
Copiar código
python3 -m twine upload --repository testpypi dist/*
Instalar la librería desde TestPyPI como se indicó en la sección de instalación.