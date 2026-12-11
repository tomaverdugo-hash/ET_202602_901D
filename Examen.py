import os
os.system ("Cls")

# .upper Mayuscula .lower Minuscula for .items : entrega key       not in

herramientas = {
    'H001' : ['Taladro percutor','electrica','taladro','bosch', 'Alemania', True],
    'H002' : ['Martillo Carpintero','Manual','Martillo','Martillo','Stanley','USA', False],
    'H003' : ['Sierra Circular','electrica','sierra','Dewalt','USA', True],
    'H004' : ['Nivel Laser','medicion','manual','nivel','leica','Suiza', False],
    'H005' : ['Juego de llaves','manual','llave','tramotina','Brasil', False],
    'H006' : ['Lijadora Orbital','electrica','lijadora','makita','Japon', True],
    }

bodega = {
    'H001' : [89990, 8],
    'H002' : [12990, 15],
    'H003' : [149990, 3],
    'H004' : [199990, 0],
    'H005' : [34990, 6],
    'H006' : [79990, 4],
}


def unidad_categoria ():
    categoria = str(input("Ingrese el nombre de una categoria: ")) .strip() .upper()
    if not herramientas:
        print("!Esta categoria no existe¡")
    
    for Categoria in herramientas:
        Categoria = herramientas (3) ,bodega (2)
    print("===== !Exito en la busqueda¡ ======")
    print(categoria)

def busqueda_herramienta ():
    p_min = int(input("Ingresa el precio menor: "))
    p_max = int(input("Ingresa el precio mayor: "))

while True:
    print("==== Menu Principal ====")
    print("1. Unidad de categoria ")
    print("2. Busqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar Herramienta")
    print("5. Elminar Herramienta")
    print("6. salir ")

    opcion = int(input("Ingresa una opcion: "))   

    if opcion == 1:
        unidad_categoria()
    elif opcion == 6:
        print ("Saliendo....")
        break
  