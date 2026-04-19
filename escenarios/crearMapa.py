import json
import sys
def from_txt(fichero):
	mundo=[]
	with open(fichero, "r") as f:
		nivel = f.readlines()
		for i in range(len(nivel)):
			x=0
			for caracter in nivel[i]:
				x += 1
				match caracter:
					case "h":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"hierba"]
						mundo.append(bloque)
					case "m":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"madera"]
						mundo.append(bloque)
					case "t":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"tierra"]
						mundo.append(bloque)
					case "c":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"moneda"]
						mundo.append(bloque)
					case "e":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"enemigo"]
						mundo.append(bloque)
					case "f":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"fin"]
						mundo.append(bloque)

					case "?":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"suerte"]
						mundo.append(bloque)
					case "p":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"plataforma"]
						mundo.append(bloque)
					case "a":
						x1=64*x
						y1=((len(nivel)-1)-i)*64
						bloque=[x1,y1,"agua"]
						mundo.append(bloque)
	
	with open (f"{fichero.split('.')[0]}.json", "w") as n:
		json.dump(mundo,n)

from_txt(sys.argv[1])
		
				