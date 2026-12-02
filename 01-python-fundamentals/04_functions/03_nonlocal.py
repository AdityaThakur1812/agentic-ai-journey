def game():
    a = 3
    def det(): 
        
        nonlocal a # takes value from the just above layer
        
        print(a)
    det()
a =4
game()

def game1():
    b = 5
    def det():
        global b #takes value from the the global variable
        print(b)
    det()

b = 1
game1()