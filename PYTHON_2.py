from email.mime import base
import math
class FiguraGeometrica:
    def descripcion(self):
        raise NotImplementedError("Metodo abstracto")
    def area(self):
        raise NotImplementedError("Metodo abstracto")
class Circulo(FiguraGeometrica):
    def __init__(self,radio):
        self.radio=radio
    def descripcion(self):
        return "Figura geometrica circulo"
    def area(self):
        return math.pi*self.radio**2

class Triangulo(FiguraGeometrica):
    def __init__(self,base,altura):
        self.base=base
        self.altura=altura
    def descripcion(self):
        return "Figura geometrica triangulo"
    def area(self):
        return (self.base*self.altura)/2

class Cuadrilatero(FiguraGeometrica):
    def __init__(self,lado1,lado2):
        self.lado1=lado1
        self.lado2=lado2
    def descripcion(self):
        if self.lado1==self.lado2:
            return "Figura geometrica cuadrado"
        else:
            return "Figura geometrica rectangulo"
    def area(self):
        if self.lado1==self.lado2:
            return self.lado1**2
        else:
            return self.lado1*self.lado2

def main():
     while True:
            print ("--Menu---")
            print ("1. Circulo")
            print ("2. Triangulo")
            print ("3. Cuadrilatero")
            print ("4. Salir")
            
            while True:
             try:
                 opcion =int(input("Ingrese una opcion (1-4): "))
                 if opcion >0 and opcion<=4:
                     break
                 else:
                     print("Error: Debe ingresar un numero entre 1 y 4. Intente de nuevo.")
             except ValueError:
                    print("Error: Debe inggresar un numero entero. Intente de nuevo.")

            if opcion==1:
                while True:
                    try:
                        radio=float(input("Ingrese el radio del circulo: "))
                        if radio>0:
                         circulo=Circulo(radio)
                         print (circulo.descripcion())
                         print ("El area del circulo es: ",circulo.area())
                         break 
                        else:
                            print("Error: El valor debe ser mayor a 0. Intente de nuevo.")
                    except ValueError:
                        print("Error: El valor del radio debe ser un numero positivo. Intente de nuevo.") 
            elif opcion==2:
               while True:
                   try:
                       base=int(input("Ingresa un numero para la base del triangulo: "))
                       if base>0:
                           altura=int(input("Ingresa un numero para la altura del triangulo: "))
                           if altura>0:
                               triangulo = Triangulo(base,altura)
                               print (triangulo.descripcion())
                               print (f"El area del triangulo es: {triangulo.area()}")
                               break
                           else:
                               print("Error: El valor debe ser mayor a 0. Intente de nuevo.")
                       else:
                           print("Error: El valor debe ser mayor a 0. Intente de nuevo.")

                   except ValueError:
                          print("Error: El valor debe ser un numero positivo. Intente de nuevo.")

            elif opcion==3:
                while True:
                    try:
                        lado1=int(input("Ingresa un numero para el lado 1 del cuadrilatero: "))
                        if lado1>0:
                            lado2=int(input("Ingresa un numero para el lado 2 del cuadrilatero: "))
                            if lado2>0:
                                cuadrilatero=Cuadrilatero(lado1,lado2)
                                print (cuadrilatero.descripcion())
                                print (f"El area del cuadrilatero es: {cuadrilatero.area()}")
                                break
                            else:
                                print("Error: El valor debe ser mayor a 0. Intente de nuevo.")
                        else:
                            print("Error: El valor debe ser mayor a 0. Intente de nuevo.")
                    except ValueError:
                        print("Error: El valor debe ser un numero positivo. Intente de nuevo.")

            elif opcion==4:
                print ("Saliendo del programa...")
                break
            else:
                print ("Opcion no valida")
                continue
       
if __name__=="__main__":
    main()






