class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Object Status:", self.status)

    def __del__(self):
        print("Destructor called: Demo object is being destroyed.")


obj = Demo()
del obj
