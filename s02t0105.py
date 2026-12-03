from array import  array as arr 

#Impresion de una tabla
def print_table(input_table):
   #Imprimiendo cada elemento 
   for row in input_table:
     for column in row:
        print(column , end=",")
     print("\b ")  

table = [
    arr('i',[1,2,3]),
    arr('i',[4,5,6]),
    arr('i',[7,8,9]),
]


print_table(table)

#Insercion
row = 1
column = 2
value = 99

#Insertar en la fila una columnak
table[row].insert(column, value)
#Imprimiendo tabla
print("---Despues de la insercion---")
print_table(table) #DRY

#iNSERTANDO UNA FILA COMPLETA
new_row = arr('i',[100,200,300])
pos = 1
table.insert(pos, new_row)

#Imprimiendo tabla
print("---Despues de la insercion de la fila---")
print_table(table) #DRY

#Eliminacion de elementos
del table[2]

#Imprimiendo mensaje
print("---Despues de la eliminacion de la fila---")
print_table(table) #DRY