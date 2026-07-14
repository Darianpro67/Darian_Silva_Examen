import os
os.system("cls")

#Primero creamos la lista que va recorrer darian :v
productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
    
} 

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
    
}

def menu_principal():
    os.system("cls")
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

def seleccionar_opcion():
    try:
        opcion = int(input("Seleccionne una opcion: "))
        if opcion <= 0 or opcion >= 6:
            print("Seleccione una opcion valida")
            input("Presione enter para continuar")
            return seleccionar_opcion()
        return opcion
    except:
        error_numeros()
        return seleccionar_opcion()
    
def error_numeros():
    print("Error, la opcion a seleccionar debe ser numerica!")
    input("presione enter para continuar")

def unidades_categoria(categoria):
    os.system("cls")
    categoria = categoria.lower()
    total = 0
    for codigo in productos:
        datos_productos = productos[codigo]
        tipo_productos = datos_productos[1].lower()
        if tipo_productos == categoria:
            ejemplares = stock[codigo][1]
            total = total + ejemplares
    print(f"total de ejemplares {categoria}, {total}")
    input("Presione enter para continuar")




def buscar_por_precio():
    p_min, p_max = validar_rango_precio()
    busqueda_precio(p_min,p_max)

def validar_rango_precio():
    try:
        p_min = int(input("Ingrese el valor menor: "))
        p_max = int(input("Ingrese el valor mayor: "))

        if p_min <=0 or p_max <= 0 or p_min > p_max:
            print("Los valores no son validos. intente nuevamente")
            input("Presione enter para continuar")
            return validar_rango_precio()
        return p_min,p_max
    except:
        error_numeros()
        return validar_rango_precio()
    
def buscar_por_precio():
    p_min, p_max = validar_rango_precio()
    busqueda_precio(p_min,p_max)

def validar_rango_precio():
    try:
        p_min = int(input("Ingrese el valor menor: "))
        p_max = int(input("Ingrese el valor mayor: "))

        if p_min <=0 or p_max <= 0 or p_min > p_max:
            print("Los valores no son validos. intente nuevamente")
            input("Presione enter para continuar")
            return validar_rango_precio()
        return p_min,p_max
    except:
        error_numeros()
        return validar_rango_precio()
    
def busqueda_precio(p_min,p_max):
    os.system("cls")
    resultados = []
    for codigo in stock:
        precio = stock[codigo][0]
        disponible = stock[codigo][1]
        if precio > p_min and precio < p_max and disponible !=0:
            nombre = productos[codigo][0]
            resultados.append(nombre + "--" + codigo)
    
    resultados.sort()

    if len(resultados) == 0:
        print("No hay producto con ese rango de precio")
        input("Presione enter para continuar")
    else:
        for item in resultados:
            print(item)

    input("Presione enter para continuar")

def opcion_actualizar_precio():
    seguir = "s"
    while seguir == "s":
        codigo = input("Ingrese el codigo del producto a actualizar: ")
        nuevo_precio = validar_precio()
        resultados = actualizar_precio(codigo, nuevo_precio)
        if resultados == True:
            print("Precio actualizado")
        else:
            print("el codigo no existe")
        
        seguir = input("Desea actualizar otro precio (s/n): ")

def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if codigo in stock:
        stock[codigo][0] = nuevo_precio
        return True
    else:
        return False
    
def validar_precio():
    try:
        precio = int(input("Ingrese el valor: "))
        if precio <=0:
            print("El valor tiene que ser mayor a 0")
            input("Presione enterr para continuar")
            return validar_precio()
        return precio
    except:
        error_numeros()
        return validar_precio()
    
def agregar_producto():
    codigo = validar_codigo()
    nombre = validar_nombre()
    categoria = validar_categoria()
    marca = validar_marca()
    peso_kg = validar_peso() 
    es_importado = validar_importacion()
    es_para_cachorro = validar_cachorro
    precio = validar_precio()
    unidades = validar_unidades()

    productos[codigo] = [nombre,categoria,marca,peso_kg,es_importado,es_para_cachorro]
    stock[codigo] = [precio,unidades]

    print("Producto agregado")
    input("Presione enter para continuar")




def validar_codigo():
    codigo = input("Ingrese el codigo: ").upper()
    if codigo.strip() == "" or codigo in productos:
        print("El codigo no es valido o ya existe")
        input("Presione enter")
        return validar_codigo()
    return codigo
    
def validar_nombre():
    nombre = input("Ingrese el nombre ").upper()
    if nombre.strip() == "" or nombre in productos:
        print("El nombre no es valido o ya existe")
        input("presione enter para continuar")
        return validar_nombre()
    return nombre 
    
def validar_categoria():
    categoria = input("Ingrese una categoria ").upper()
    if categoria.strip () == "" or categoria in productos:
        print("La categoria no es valida o ya existe. ")
        input("Presione enter para continuar")
        return validar_categoria
    return categoria
    
def validar_marca():
    marca = input("Ingrese una marca ").upper()
    if marca.strip() == "" or marca in productos:
        print("La marca es invalida o ya existe")
        input("Presione enter para continuar")
        return validar_marca
    return marca


def validar_peso():
    try:
        peso = float(input("Ingrese el peso del producto: "))
        if peso <=0:
            print("El peso tiene que ser mayor a 0")
            input("Presione enter para continuar")
            return validar_peso()
        return peso
    except:
        error_numeros()
        return validar_peso


def validar_importacion():
    importacion = input("Ingrese la importacion del producto: ")
    if importacion.strip() == "" or importacion in productos:
        print("La importacion no es valida o ya existe")
        input("Presione enter para continuar")
        return validar_importacion
    return importacion

def validar_cachorro():
    cachorro = input("Es para cachorro?")
    if cachorro.strip() == "" or cachorro in productos:
        print("El item no es valido o no existe")
        input("Presione enter para continuar")
        return validar_importacion
    return validar_cachorro

def validar_precio():
    try:
        precio = int(input("Ingrese la edad: "))
        if precio <=0:
            print("el precio tiene que ser mayor a 0")
            input("Presione enter")
            return validar_precio()
        return precio
    except:
        error_numeros()
        return validar_precio()
    

def validar_unidades():
    
    try:
        unidades = int(input("Ingrese la unidad: "))
        if unidades <=0:
            print("el precio tiene que ser mayor a 0")
            input("Presione enter")
            return validar_precio()
        return unidades
    except:
        error_numeros()
        return validar_precio()
    
    

def eliminar_producto():
    codigo = codigo.upper
    if codigo[productos]:
        del productos[codigo]
        del stock[codigo]
        return True
    else:
        print("Producto no encontrado")
        return False





def main():
    while True:
        menu_principal()
        opcion = seleccionar_opcion()
        match opcion:
            case 1:
                categoria = input("Ingrese la categoria a buscar: ")
                unidades_categoria(categoria)
            case 2:
                buscar_por_precio()
            case 3:
                opcion_actualizar_precio()
            case 4:
                agregar_producto()
            case 5:
                codigo = input("Ingrese el codigo del producto a eliminar: ")
                resultados = eliminar_producto(codigo)
                if resultados == True:
                    print("Producto eliminado")
                else:
                    print("El codigo no existe")
                input("Presione enter para continuar")
            case 6:
                print("Gracias por usar nuestro software!")
                return
main()
            




