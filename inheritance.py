class Kendaraan:
    def __init__(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun

    def info(self):
        return f"Merek: {self.merek}, Tahun: {self.tahun}"
    
    def nyalakan(self):
        print(f"{self.merek} dinyalakan")

class Mobil(Kendaraan):
    def __init__(self, merek, tahun, roda):
        super().__init__(merek, tahun)
        self.roda = roda

    def klakson(self):
        print(f"Mobil {self.info()} memiliki klalson")

class Motor(Kendaraan):
    def klakson(self):
        print(f"Motor {self.info()} memiliki klalson")

avanza = Mobil("Avanza", 2020, 4)
print(avanza.info())
avanza.nyalakan()
avanza.klakson()