###
# EXERCICIS - Disseny i composició
# Construeix la classe SistemaMonitoratge progressivament als exercicis 1-3.
# Reutilitza o copia la classe Sensor del bloc 11 o del material de teoria.
# Sensor té nom, unitat, registrar(valor) i ultima_lectura().
###
from cmath import isfinite


class Sensor:
    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []
    
    def registrar(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("La lectura ha de ser un nombre.")
        if isinstance(valor, float) and not isfinite(valor):
            raise ValueError("La lectura ha de ser finita.")
        self.lectures.append(valor)
    
    def ultima_lectura(self):
        return self.lectures[-1] if self.lectures else None

# Exercici 1 - Bàsic - Organitzar sensors
# Dissenya SistemaMonitoratge amb un diccionari sensors inicialment buit.
# Implementa afegir_sensor(sensor), amb el nom del sensor com a clau.
# Si el nom ja existeix, llança ValueError i conserva el sensor original.
# Afegeix Sensor("T1", "°C") i Sensor("H1", "%").
# Mostra list(sistema.sensors). Sortida esperada. ['T1', 'H1']
# Intenta afegir un segon T1, captura ValueError i mostra Nom duplicat.
# Cas límit. El sistema acabat de crear té zero sensors.
class SistemaMonitoratge:
    def __init__(self):
        self.sensors = {}

    def afegir_sensor(self, sensor):
        if sensor.nom in self.sensors:
            raise ValueError(f"El sensor '{sensor.nom}' ja existeix.")
        self.sensors[sensor.nom] = sensor

    def registrar(self, nom, valor):
        if nom not in self.sensors:
            raise ValueError(f"No existeix cap sensor amb nom '{nom}'.")
        self.sensors[nom].registrar(valor)

    def resum(self):
        resultat = []
        for sensor in self.sensors.values():
            resultat.append({
                "sensor": sensor.nom,
                "unitat": sensor.unitat,
                "valor": sensor.ultima_lectura(),
            })
        return resultat

    def alarmes(self, unitat, llindar):
        resultat = []
        for sensor in self.sensors.values():
            ultima = sensor.ultima_lectura()
            if sensor.unitat == unitat and ultima is not None and ultima > llindar:
                resultat.append(sensor.nom)
        return resultat


sistema = SistemaMonitoratge()
print(len(sistema.sensors))

sistema.afegir_sensor(Sensor("T1", "°C"))
sistema.afegir_sensor(Sensor("H1", "%"))
print(list(sistema.sensors))

try:
    sistema.afegir_sensor(Sensor("T1", "°C"))
except ValueError:
    print("Nom duplicat")


# Exercici 2 - Bàsic - Delegar el registre
# Afegeix registrar(nom, valor), que busca el sensor i crida el seu registrar.
# Si el nom és desconegut, llança ValueError sense crear cap sensor.
# Registra 20.0 i 24.0 a T1, i 50.0 a H1.
# Mostra les últimes lectures. Sortides esperades. 24.0 i 50.0
# Intenta registrar 3.3 a V1 i "error" a T1, captura cada ValueError i
# mostra Registre rebutjat per cada intent. T1 ha de conservar 24.0.
# Cas límit. La validació numèrica es delega al Sensor corresponent.
sistema.registrar("T1", 20.0)
sistema.registrar("T1", 24.0)
sistema.registrar("H1", 50.0)
print(sistema.sensors["T1"].ultima_lectura())
print(sistema.sensors["H1"].ultima_lectura())

try:
    sistema.registrar("V1", 3.3)
except ValueError:
    print("Registre rebutjat")

try:
    sistema.registrar("T1", "error")
except ValueError:
    print("Registre rebutjat")

print(sistema.sensors["T1"].ultima_lectura())


# Exercici 3 - Intermedi - Produir un resum
# Afegeix resum(). Retorna una llista de diccionaris amb les claus sensor,
# unitat i valor. valor és l'última lectura o None si l'històric és buit.
# Conserva l'ordre d'incorporació dels sensors.
# En un sistema nou, afegeix T1 en °C i H1 en %, i registra 22.5 a T1.
# Sortida esperada
# [{'sensor': 'T1', 'unitat': '°C', 'valor': 22.5},
#  {'sensor': 'H1', 'unitat': '%', 'valor': None}]
# Cas límit. El resum d'un sistema sense sensors és [].
# Dibuixa també les dues classes i una associació amb 0..* al costat Sensor.
# Explica que un sistema pot contenir zero o diversos sensors.
sistema_resum = SistemaMonitoratge()
print(sistema_resum.resum())

sistema_resum.afegir_sensor(Sensor("T1", "°C"))
sistema_resum.afegir_sensor(Sensor("H1", "%"))
sistema_resum.registrar("T1", 22.5)
print(sistema_resum.resum())


# Exercici 4 - Repte opcional - Seleccionar alarmes
# Afegeix alarmes(unitat, llindar). Retorna els noms dels sensors de la unitat
# indicada amb última lectura estrictament superior al llindar.
# Ignora els sensors sense lectures i conserva l'ordre d'incorporació.
# Dades. T1 (°C, 28.0), T2 (°C, 25.0), H1 (%, 70.0) i T3 (°C, sense lectures).
# alarmes("°C", 25.0) retorna ['T1'].
# alarmes("V", 3.0) retorna []. En un sistema buit també retorna [].
# Cas límit. Una lectura igual al llindar no genera alarma.
# Raona per què comparem només mesures amb la mateixa unitat.
