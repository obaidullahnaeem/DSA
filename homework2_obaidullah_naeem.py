##

class flower :
    def __init__(self,name,num_petals,price):
        self.name=str(name)
        self.num_petals=int(num_petals)
        self.price=float(price)

    def set_name(self):  return self.name
        
    def set_petal(self):  return self.num_petals

    def set_price(self):  return self.price
        
