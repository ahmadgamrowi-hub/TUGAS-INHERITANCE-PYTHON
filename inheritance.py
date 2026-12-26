class Kendaraan:
    def __init__(self, nama, merk):
        self.nama = nama
        self.merk = merk

    def info(self):
        print(f"{self.nama} adalah kendaraan merk {self.merk}")

    def bergerak(self):
        print(f"{self.nama} sedang berjalan")


class Mobil(Kendaraan):
    def suara(self):
        print(f"{self.nama} berbunyi Tin Tin!")

    def jalan(self):
        print(f"{self.nama} berjalan menggunakan 4 roda")


class Motor(Kendaraan):
    def suara(self):
        print(f"{self.nama} berbunyi Brmmm!")

    def jalan(self):
        print(f"{self.nama} berjalan menggunakan 2 roda")


mobil = Mobil("Avanza", "Toyota")
motor = Motor("Vario", "Honda")

mobil.info()
mobil.suara()
mobil.jalan()

print()

motor.info()
motor.suara()
motor.jalan()