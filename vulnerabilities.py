
def launch_pruebas_ruff_sonar():
    x = prueba1()
    prueba2()
    prueba3(10)
    
    return x



def prueba1():
    try:
        x = 10 / 0
    except ():
        print("Error capturado")
    return x
 

def prueba2():
    funciones = []

    for i in range(5):
        def prueba():
            print(i)

        funciones.append(prueba)

    for funcion in funciones:
        funcion()
    

def prueba3(x):
    if x > 1:
        print(1)
    if x > 2:
        print(2)
    if x > 3:
        print(3)
    if x > 4:
        print(4)
    if x > 5:
        print(5)
    if x > 6:
        print(6)
    if x > 7:
        print(7)
    if x > 8:
        print(8)
    if x > 9:
        print(9)
    if x > 10:
        print(10)
    if x > 11:
        print(11)
    if x > 12:
        print(12)
    if x > 13:
        print(13)
    if x > 14:
        print(14)
    if x > 15:
        print(15)
    if x > 16:
        print(16)
        
