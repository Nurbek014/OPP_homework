class Avtomobil:
  def __init__(self, model, yil, tezlik):
    self.model = model
    self.yil = yil
    self.tezlik = tezlik

  def tezlashtir(self):
    self.tezlik += 10

  def sekinlashtir(self):
    self.tezlik -= 10

  def info(self):
    print("Model:", self.model)
    print("Yil:", self.yil)
    print("Tezlik:", self.tezlik)


a = Avtomobil("Toyota Camry", 2020, 0)

a.tezlashtir()
a.tezlashtir()
a.tezlashtir()
a.sekinlashtir()

a.info()