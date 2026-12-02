class GuitarraElectrica:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.conectada = False

    def conectar(self):
        self.conectada = True
        print(f"{self.marca} {self.modelo} ({self.color}) conectada al amplificador.")

    def tocar(self, cancion):
        if self.conectada:
            print(f"Tocando '{cancion}' en la {self.marca} {self.modelo}.")
        else:
            print(f"Conecta primero la {self.marca} {self.modelo} antes de tocar '{cancion}'.")


guitarra_1 = GuitarraElectrica("Fender", "Stratocaster", "Sunburst")
guitarra_2 = GuitarraElectrica("Ibanez", "RG550", "Negro Mate")

guitarra_1.tocar("Aces High")
guitarra_1.conectar()
guitarra_1.tocar("Aces High")

guitarra_2.conectar()
guitarra_2.tocar("Pull Me Under")
