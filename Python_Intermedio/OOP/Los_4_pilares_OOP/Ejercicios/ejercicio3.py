# En Python, la herencia múltiple permite que una clase herede atributos y métodos de más de una clase base.
# Usos más habituales:
#   - Mixins (comportamiento transversal): Añadir funcionalidades puntuales (serialización a JSON, logging, auditoría, exportación) a varias clases sin meterlas en una jerarquía rígida 
#   - Interfaces o clases base abstractas (ABC): Exigir o combinar contratos (por ejemplo, combinar capacidades tipo iterable, dimensionable o contenedor).
#   - Capacidades independientes: Unir dos dominios que no tienen relación padre-hijo entre sí (por ejemplo, reloj + calendario o habilidades de un objeto).
#   - Adaptación en frameworks: Personalizar clases de librerías (muy común en vistas/CBV de frameworks web o widgets de UI)

#Ejemplo: Modelar un Smartphone que hereda capacidades de un Teléfono y de una Cámara

class Phone:
    def __init__(self, number, **kwargs):
        super().__init__(**kwargs)
        self.number = number

    def call(self, destination):
        return f"Calling From {self.number} a {destination}..."


class Camera:
    def __init__(self, megapixels, **kwargs):
        super().__init__(**kwargs)
        self.megapixels = megapixels

    def take_photo(self) -> str:
        return f"photo taken with {self.megapixels} MP."


class Smartphone(Phone, Camera):
    def __init__(self, model, number, megapixels):
        super().__init__(number=number, megapixels=megapixels)
        self.model = model

    def token(self):
        return f"{self.model} | Tel: {self.number} | Camera: {self.megapixels} MP"


cellular = Smartphone(model="Pixel 10", number="555-0199", megapixels=50)
print(cellular.token())
print(cellular.call("Ana"))
print(cellular.take_photo())

