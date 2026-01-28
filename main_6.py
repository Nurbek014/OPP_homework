class Kurs:
  def __init__(self, nomi, davomiylik):
    self.nomi = nomi
    self.davomiylik = davomiylik
    self.talabalar = []

  def talaba_qoshish(self, ism):
    self.talabalar.append(ism)

  def talabalar_soni(self):
    print(len(self.talabalar))


k = Kurs("Python", 3)

k.talaba_qoshish("Ali")
k.talaba_qoshish("Vali")
k.talaba_qoshish("Hasan")

k.talabalar_soni()