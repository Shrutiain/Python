class Fan:
    def __init__(self):
        self.color='White'
        self.wings=4

    def start(self):
        print("Fan started rotating")

    def stop(self):
        print("Fan stopped rotating")

Usha=Fan()
print("The color of Usha Fan is :",Usha.color)
print("The number of wings of Usha Fan is :",Usha.wings)
Usha.start()
Usha.stop()
#print(self.wings)
