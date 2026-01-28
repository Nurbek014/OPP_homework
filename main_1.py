class Mahsulot:
  def __init__(self, nom, narx, miqdor):
    self.nom = nom
    self.narx = narx
    self.miqdor = miqdor

  def sotib_ol(self, miqdor):
    self.miqdor -= miqdor

  def qolgan_miqdor(self):
    return self.miqdor


m = Mahsulot("Non", 3000, 10)

m.sotib_ol(2)
m.sotib_ol(3)

print(m.qolgan_miqdor())