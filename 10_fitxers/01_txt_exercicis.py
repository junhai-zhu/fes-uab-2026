###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###
from pathlib import Path
from tempfile import TemporaryDirectory
# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
missatge_inicial = "Sensor de tensió actiu\n"

def desar_missatge(ruta, missatge):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(missatge)

def llegir_missatge(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return f.read()


# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

def comptar_lectures(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return sum(1 for linia in f if linia.strip())


# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

def llegir_valides(ruta):
    valors = []
    with open(ruta, "r", encoding="utf-8") as f:
        for linia in f:
            if linia.strip():
                try:
                    valors.append(float(linia.strip()))
                except ValueError:
                    continue
    return valors

# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
esdeveniments = ["Inici", "Aturada"]

def afegir_esdeveniment(ruta, missatge):
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(missatge + "\n")
        
def main():
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "prova.txt"
        desar_missatge(ruta, missatge_inicial)
        print(repr(llegir_missatge(ruta)))  # 'Sensor de tensió actiu\n'
        desar_missatge(ruta, "")
        print(repr(llegir_missatge(ruta)))  # ''

        desar_missatge(ruta, contingut_registre)
        print(comptar_lectures(ruta))  # 2
        desar_missatge(ruta, "")
        print(comptar_lectures(ruta))  # 0
        try:
            comptar_lectures(Path(carpeta) / "absent.txt")
        except FileNotFoundError:
            print("S'ha propagat FileNotFoundError")

        desar_missatge(ruta, contingut_amb_error)
        print(llegir_valides(ruta))  # [20.0, 22.0]
        desar_missatge(ruta, "error\n\n")
        print(llegir_valides(ruta))  # []

        registre = Path(carpeta) / "esdeveniments.txt"
        afegir_esdeveniment(registre, esdeveniments[0])
        afegir_esdeveniment(registre, esdeveniments[1])
        print(repr(llegir_missatge(registre)))

if __name__ == "__main__":
    main()