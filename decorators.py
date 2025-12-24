def decor(function):
    def inner(name):
        if name=='Ankit':
            print(name,"likes pulao")
        else:
            function(name)
    return inner
@decor
def choice(name):
    print(name,"likes biryani")
choice("Ayush")
choice("Punith")
choice("Ankit")
