class Rectangle():
    def __init__(self,l,w):
            self.l=l
            self.w=w
    def area(self):
          return self.l*self.w

rect=Rectangle(12,10)
print("Dimension of rectange- length: %d width: %d"%(rect.l,rect.w))
print("Area of rectangle:", rect.area())