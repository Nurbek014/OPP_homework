class BankHisob:
  def __init__(self, ism):
    self.ism = ism
    self.balans = 0

  def deposit(self, summa):
    self.balans += summa

  def yechib_ol(self, summa):
    if summa <= self.balans:
        self.balans -= summa

  def hisob(self):
    return self.balans


h = BankHisob("Ali")

h.deposit(1000)
h.yechib_ol(400)

print(h.hisob())