class Mahasiswa:
    nim = 1
    nama = ""

    def intro(self):
        print(f'Hi, im {self.nama}')

    def getNim(self):
        print(self.nim)
    
    def facNim(self):
        def hitung_rekursif(n):
            if n <= 1:
                return 1
            else:
                return n * hitung_rekursif(n - 1)
        
        return hitung_rekursif(self.nim)

mahasiswa = Mahasiswa()
mahasiswa.nim = 5
mahasiswa.nama = "lashd"

mahasiswa.intro()
mahasiswa.getNim()
print(mahasiswa.facNim())

print(type(mahasiswa))