class Puesto:
    def __init__(self, codigo=0, descripcion="", areaSolicitante="", plazasRequeridas=0, sueldo=0.0):
        self.codigo = codigo
        self.descripcion = descripcion
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo

    def __str__(self):
        return f"Cod:{self.codigo} | {self.descripcion} | Area:{self.areaSolicitante} | Plazas:{self.plazasRequeridas} | Sueldo:{self.sueldo}"


lista_puestos = []
opcion = 0

while opcion != 6:
    opcion = int(input("\n1-Agregar\n2-Mostrar\n3-Borrar\n4-Buscar sueldo\n5-Puestos a contratar\n6-Salir\n"))

    if opcion == 1:
        codigo = int(input("Ingrese codigo:\n"))
        descripcion = input("Ingrese descripcion:\n")
        area = input("Ingrese area solicitante:\n")
        plazas = int(input("Ingrese plazas:\n"))
        sueldo = float(input("Ingrese sueldo:\n"))

        if len(descripcion) < 3:
            print("Error en descripcion")
        elif len(area) < 3:
            print("Error en area")
        elif codigo <= 0:
            print("Error en codigo")
        elif plazas <= 0:
            print("Error en plazas")
        elif sueldo <= 0:
            print("Error en sueldo")
        else:
            existe = False

            for puesto in lista_puestos:
                if puesto.codigo == codigo:
                    existe = True
                elif puesto.descripcion == descripcion:
                    existe = True
                elif puesto.areaSolicitante == area:
                    existe = True

            if existe == True:
                print("Ya existe un puesto")
            else:
                nuevo_puesto = Puesto(codigo, descripcion, area, plazas, sueldo)
                lista_puestos.append(nuevo_puesto)
                print("Agregado")

    elif opcion == 2:
        for puesto in lista_puestos:
            print(puesto)

    elif opcion == 3:
        codigo = int(input("Ingrese codigo a eliminar:\n"))

        n = len(lista_puestos)
        for i in range(n-1):
            for j in range(n-1-i):
                if lista_puestos[j].codigo < lista_puestos[j+1].codigo:
                    lista_puestos[j], lista_puestos[j+1] = lista_puestos[j+1], lista_puestos[j]

        encontrado = False
        for i in range(len(lista_puestos)):
            if lista_puestos[i].codigo == codigo:
                del lista_puestos[i]
                encontrado = True
                break

        if encontrado == True:
            print("Eliminado")
        else:
            print("No encontrado")

    elif opcion == 4:
        sueldo = float(input("Ingrese sueldo a buscar:\n"))

        for i in range(1, len(lista_puestos)):
            actual = lista_puestos[i]
            j = i - 1
            while j >= 0 and actual.sueldo > lista_puestos[j].sueldo:
                lista_puestos[j+1] = lista_puestos[j]
                j = j - 1
            lista_puestos[j+1] = actual

        lower = 0
        higher = len(lista_puestos) - 1
        posicion = -1

        while lower <= higher:
            middle = (lower + higher)//2
            if lista_puestos[middle].sueldo == sueldo:
                posicion = middle
                break
            elif lista_puestos[middle].sueldo < sueldo:
                higher = middle - 1
            else:
                lower = middle + 1

        if posicion == -1:
            print("No encontrado")
        else:
            i = posicion
            while i >= 0 and lista_puestos[i].sueldo == sueldo:
                print(lista_puestos[i])
                i = i - 1

            i = posicion + 1
            while i < len(lista_puestos) and lista_puestos[i].sueldo == sueldo:
                print(lista_puestos[i])
                i = i + 1

    elif opcion == 5:
        monto = float(input("Ingrese monto total:\n"))

        n = len(lista_puestos)
        for i in range(n-1):
            pos_mayor = i
            for j in range(i+1, n):
                total1 = lista_puestos[j].plazasRequeridas * lista_puestos[j].sueldo
                total2 = lista_puestos[pos_mayor].plazasRequeridas * lista_puestos[pos_mayor].sueldo
                if total1 > total2:
                    pos_mayor = j
            if pos_mayor != i:
                lista_puestos[i], lista_puestos[pos_mayor] = lista_puestos[pos_mayor], lista_puestos[i]

        total = 0
        for puesto in lista_puestos:
            costo = puesto.plazasRequeridas * puesto.sueldo
            if total + costo <= monto:
                print(puesto)
                total = total + costo