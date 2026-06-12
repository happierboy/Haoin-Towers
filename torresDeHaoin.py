aro1 = 1
aro2 = 2
aro3 = 3
columnas = [[aro1,aro2,aro3],"",""]

def mover(lista,aro):
        elementoMovido = columnas.pop(aro)
        lista.insert(1,elementoMovido)
print(mover(columnas,columnas[0][0]))        
