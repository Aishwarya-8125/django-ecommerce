class rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

s=rectangle(10, 5)
print("Length:", s.length)
print("Breadth:", s.breadth)
print("Area:", s.length * s.breadth)
print("Perimeter:", 2 * (s.length + s.breadth))