
#Creamos la lista donde alamcenaremos los vehiculos
vehiculos = []

def buscar(patente):
    for i in range(len(vehiculos)):
        if vehiculos[i]["patente"] == patente:
            return i
    return -1
    


def agergar(patente,tipo,anio,precio):
    if len(patente)!=6:
        print("Numero de caracteres no valido")
        return
    elif " " in patente:
        print("No puede tener espacion en blanco")
        return
    elif buscar(patente)>=0:
        print("No puede repetir la patente")
        return
    elif tipo not in ("sedane","suv","camioneta"):
        print("Tipo no valido")
        return
    elif anio <2015 or anio>2026:
        print("año invalido")
        return
    elif precio <= 5000000:
        print("Precio no valido")
        return
    
    auto = {"patente":patente,"tipo":tipo,"anio":anio,"precio":precio}
    vehiculos.append(auto)
    print("Vehiculo registrado")

def mostrar(patente):
    posicion = buscar(patente)
    if posicion >= 0:
        print(f"Patente encontrada : {vehiculos[posicion]}")
    else:
        print("Patente no encontrada")




def listarConIva():
    if len (vehiculos)>0:
        for i in range(len(vehiculos)):
            print (f"{"N° "} {"patente":<8} {"tipo":<10} {"Año":<6} ${"precio":<10} ")
            print(f"{i+1}.- {vehiculos[i]["patente"]:<8} {vehiculos[i]["tipo"]:<10} {vehiculos[i]["anio"]:<6} ${vehiculos[i]["precio"]:<10}")
    else:
        print("No hay vehiculos registros")
