#Paso 1: Solicitar al usuario las medidas de la pieza en cms.

medida_en_cms = float(input("Ingrese las medidas de la pieza en cms: "))

#Paso 2: Covertir la medidas de la pieza de cms a pulgadas.

medida_en_pulgadas = medida_en_cms / 2.54

#Paso 3: Mostrar las medidas convertidas en pulgadas al usuario. 

print ("Las medidas de las pieza ingresada en pulgadas son: ", medida_en_pulgadas)