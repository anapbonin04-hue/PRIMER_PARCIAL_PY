class Queue:


    def __init__(self):
        self.__elements = []

    def arrive(self, value):
        self.__elements.append(value)

    def attention(self):
        if self.size() > 0:
            return self.__elements.pop(0)

    def size(self):
        return len(self.__elements)

    def on_front(self):
        if self.size() > 0:
            return self.__elements[0]

    def show(self):
        for element in self.__elements:
            print(element)


