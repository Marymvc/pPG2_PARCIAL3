from .validators import ValidadorDatosPersonales, ValidadorDatosContacto


class Persona:
    def __init__(self):
        self.nombre = None
        self.edad = None
        self.documento = None
        self.email = None
        self.celular = None
        self.direccion = None
        self.val_personales = ValidadorDatosPersonales()
        self.val_contacto = ValidadorDatosContacto()

    # Builder para datos personales
    def con_nombre(self, nombre: str):
        if self.val_personales.validar_nombre(nombre):
            self.nombre = nombre
        else:
            raise ValueError("Nombre inválido")
        return self

    def con_edad(self, edad: int):
        if self.val_personales.validar_edad(edad):
            self.edad = edad
        else:
            raise ValueError("Edad inválida")
        return self

    def con_documento(self, documento: str):
        if self.val_personales.validar_documento_identidad(documento):
            self.documento = documento
        else:
            raise ValueError("Documento inválido")
        return self

    # Builder para datos de contacto
    def con_email(self, email: str):
        if self.val_contacto.validar_email(email):
            self.email = email
        else:
            raise ValueError("Email inválido")
        return self

    def con_celular(self, celular: str):
        if self.val_contacto.validar_celular(celular):
            self.celular = celular
        else:
            raise ValueError("Celular inválido")
        return self

    def con_direccion(self, direccion: str):
        if self.val_contacto.validar_direccion(direccion):
            self.direccion = direccion
        else:
            raise ValueError("Dirección inválida")
        return self

    def build(self):
        return {
            "nombre": self.nombre,
            "edad": self.edad,
            "documento": self.documento,
            "email": self.email,
            "celular": self.celular,
            "direccion": self.direccion,
        }
