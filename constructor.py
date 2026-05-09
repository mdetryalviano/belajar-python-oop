class Mahasiswa:
    nim = 0
    nama = ""

    def __init__(self, nim, nama):
        self.nim = nim
        self.nama =  nama

    def __str__(self):
        return f"Mahasiswa : {self.nim} - {self.nama}"

    def __eq__(self, other):
        return self.nim == other.nim and self.nama == other.nama

class BankAccount:
    no = 0
    saldo = 0

    def __init__(self, no, saldo):
        if saldo < 0:
            raise ValueError("Minimum saldo 0")
        
        self.no = no
        self.saldo

mahasiswa = Mahasiswa(12345, "Arya")
print(mahasiswa)
print(mahasiswa.nim)
print(mahasiswa.nama)

mhs = Mahasiswa(12345, "Arya")

print(mahasiswa == mhs)

acc = BankAccount(12, -1)