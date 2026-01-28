class Kitob:
  def __init__(self, nomi, muallifi, sahifalar):
    self.nomi = nomi
    self.muallifi = muallifi
    self.sahifalar = sahifalar

  def qisqa_malumot(self):
    print("Kitob nomi:", self.nomi)
    print("Muallif:", self.muallifi)
    print("Sahifa soni:", self.sahifalar)

  def katta_kitobmi(self):
    print(self.sahifalar > 300)


k1 = Kitob("Kecha va Kunduz", "Cho‘lpon", 350)
k1.qisqa_malumot()
k1.katta_kitobmi()