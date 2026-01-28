class Kitob:
  def __init__(self, nomi, muallif):
    self.nomi = nomi
    self.muallif = muallif


class Kutubxona:
  def __init__(self):
    self.kitoblar = []

  def kitob_qoshish(self, kitob):
    self.kitoblar.append(kitob)

  def qidirish(self, nom):
    for k in self.kitoblar:
        if k.nomi == nom:
            print("Topildi:")
            print("Nomi:", k.nomi)
            print("Muallif:", k.muallif)
            return
    print("Topilmadi")


k1 = Kitob("O‘tkan kunlar", "Abdulla Qodiriy")
k2 = Kitob("Kecha va Kunduz", "Cho‘lpon")
k3 = Kitob("Alkimyogar", "Paulo Coelho")

kutubxona = Kutubxona()
kutubxona.kitob_qoshish(k1)
kutubxona.kitob_qoshish(k2)
kutubxona.kitob_qoshish(k3)

kutubxona.qidirish("Kecha va Kunduz")
