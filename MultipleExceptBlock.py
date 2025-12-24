
def disp():
    try:
        a=10
        b=5
        c=a/z
        print(c)
    except ZeroDivisionError:
        print("Zero Division Error Occured and Handles")
    except NameError:
        print("Name Error Occured and Handles")
    except TypeError:
        print("Type Error Occured and Handles")
    except:
        print('Some exception occured and handled')
disp()


def disp():
    try:
        a=10
        b=0
        c=a/b
        print(c)
    except ZeroDivisionError:
        print("Zero Division Error Occured and Handles")
    except NameError:
        print("Name Error Occured and Handles")
    except TypeError:
        print("Type Error Occured and Handles")
    except:
        print('Some exception occured and handled')
disp()

def disp():
    try:
        a=10
        b=5
        c=a/"Kodnest"
        print(c)
    except ZeroDivisionError:
        print("Zero Division Error Occured and Handles")
    except NameError:
        print("Name Error Occured and Handles")
    except TypeError:
        print("Type Error Occured and Handles")
    except:
        print('Some exception occured and handled')
disp()
