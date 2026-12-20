###
# EXERCICIS - Proves, depuració i integració
# Objectiu: justificar el comportament amb exemples normals, límits i errors.
# Cada activitat parteix dels components facilitats als blocs 10 i 12.
# Per importar-los, pots reutilitzar l'adaptador de la teoria.
###
import importlib
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ARREL = Path(__file__).resolve().parents[1]
if str(ARREL) not in sys.path:
    sys.path.insert(0, str(ARREL))

modul_disseny = importlib.import_module("12_poo_disseny.01_sistema_monitoratge")
modul_csv = importlib.import_module("10_fitxers.02_csv")
modul_json = importlib.import_module("10_fitxers.03_json")
Sensor = modul_disseny.Sensor
SistemaMonitoratge = modul_disseny.SistemaMonitoratge

# Exercici 1 - Bàsic - Comprovar una conversió
# Implementa volts_a_milivolts(tensio), que multiplica una tensió numèrica
# expressada en volts per 1000. Escriu tres assert amb missatges entenedors.
# Entrades i sortides esperades: 0 → 0, 1.2 → 1200.0, -0.5 → -500.0.
# El valor negatiu representa una tensió amb polaritat inversa.
# Executa el fitxer i imprimeix "Exercici 1 superat" si totes passen.
def volts_a_milivolts(tensio):
    return tensio * 1000


def comprovar_conversio():
    assert volts_a_milivolts(0) == 0, "El valor 0 ha de retornar 0"
    assert volts_a_milivolts(1.2) == 1200.0, "1.2 V ha de ser 1200.0 mV"
    assert volts_a_milivolts(-0.5) == -500.0, "-0.5 V ha de ser -500.0 mV"
    print("Exercici 1 superat")


# Exercici 2 - Bàsic - Comportament d'un sensor
# Crea TestSensor, derivada de unittest.TestCase, amb quatre mètodes test_.
# Utilitza el Sensor facilitat al bloc 12, sense modificar-ne el codi.
# 1. T1 acabat de crear: ultima_lectura() i mitjana() retornen None.
# 2. V1 amb 0.1 i 0.2: última lectura 0.2 i mitjana aproximada 0.15.
# 3. T1 i T2 són instàncies diferents: registrar 22.5 a T1 deixa T2 buit.
# 4. T1 conté 22.5: registrar "desconnectat" genera ValueError i conserva 22.5.
# Empra assertEqual, assertAlmostEqual, assertIsNone i assertRaises.
# Sortida esperada del runner per aquesta classe: 4 proves correctes, OK.
class TestSensor(unittest.TestCase):
    def test_sensor_nou_buit(self):
        t1 = Sensor("T1", "°C")
        self.assertIsNone(t1.ultima_lectura())
        self.assertIsNone(t1.mitjana())

    def test_lectures_i_mitjana(self):
        v1 = Sensor("V1", "V")
        v1.registrar(0.1)
        v1.registrar(0.2)
        self.assertEqual(v1.ultima_lectura(), 0.2)
        self.assertAlmostEqual(v1.mitjana(), 0.15)

    def test_instancies_independents(self):
        t1 = Sensor("T1", "°C")
        t2 = Sensor("T2", "°C")
        t1.registrar(22.5)
        self.assertIsNone(t2.ultima_lectura())

    def test_lectura_invalida_conserva_estat(self):
        t1 = Sensor("T1", "°C")
        t1.registrar(22.5)
        with self.assertRaises(ValueError):
            t1.registrar("desconnectat")
        self.assertEqual(t1.ultima_lectura(), 22.5)


# Exercici 3 - Intermedi - Persistència del resum
# Crea TestIntegracio amb sis proves, tres per CSV i tres per JSON.
# A la prova de dades completes crea un SistemaMonitoratge nou, afegeix T1
# (°C) i H1 (%), registra 22.5 a T1 i 48.0 a H1, i desa el resum temporalment.
# Recupera les dades amb les funcions facilitades al bloc 10 i compara-les.
# Ordre esperat: primer T1, després H1.
# Resultat esperat en tots dos formats:
# [{"sensor": "T1", "unitat": "°C", "valor": 22.5},
#  {"sensor": "H1", "unitat": "%", "valor": 48.0}]
# Afegeix lectures_disponibles(sistema), que exclou del resum els sensors
# sense lectures. Les files amb valor 0 s'han de conservar.
# Verifica també aquests dos casos en cadascun dels formats:
# - Sistema sense sensors: recuperes [].
# - T1 (°C) sense lectures i V1 (V) amb 0: recuperes només
#   [{"sensor": "V1", "unitat": "V", "valor": 0.0}].
# Usa TemporaryDirectory, Path i els components de la teoria.
# Sortida esperada per aquesta classe: 6 proves correctes, OK.
def lectures_disponibles(sistema):
    resultat = []
    for fila in sistema.resum():
        if fila["valor"] is not None:
            resultat.append(fila)
    return resultat


class TestIntegracio(unittest.TestCase):
    def test_dades_completes_csv(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("H1", "%"))
        sistema.registrar("T1", 22.5)
        sistema.registrar("H1", 48.0)
        esperat = [
            {"sensor": "T1", "unitat": "°C", "valor": 22.5},
            {"sensor": "H1", "unitat": "%", "valor": 48.0},
        ]
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "resum.csv"
            modul_csv.desar_csv(ruta, lectures_disponibles(sistema))
            recuperat = modul_csv.llegir_csv(ruta)
        self.assertEqual(recuperat, esperat)

    def test_dades_completes_json(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("H1", "%"))
        sistema.registrar("T1", 22.5)
        sistema.registrar("H1", 48.0)
        esperat = [
            {"sensor": "T1", "unitat": "°C", "valor": 22.5},
            {"sensor": "H1", "unitat": "%", "valor": 48.0},
        ]
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "resum.json"
            modul_json.desar_json(ruta, lectures_disponibles(sistema))
            recuperat = modul_json.llegir_json(ruta)
        self.assertEqual(recuperat, esperat)

    def test_sistema_buit_csv(self):
        sistema = SistemaMonitoratge()
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "buit.csv"
            modul_csv.desar_csv(ruta, lectures_disponibles(sistema))
            recuperat = modul_csv.llegir_csv(ruta)
        self.assertEqual(recuperat, [])

    def test_sistema_buit_json(self):
        sistema = SistemaMonitoratge()
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "buit.json"
            modul_json.desar_json(ruta, lectures_disponibles(sistema))
            recuperat = modul_json.llegir_json(ruta)
        self.assertEqual(recuperat, [])

    def test_sensor_sense_lectures_i_zero_csv(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("V1", "V"))
        sistema.registrar("V1", 0)
        esperat = [{"sensor": "V1", "unitat": "V", "valor": 0.0}]
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "mixt.csv"
            modul_csv.desar_csv(ruta, lectures_disponibles(sistema))
            recuperat = modul_csv.llegir_csv(ruta)
        self.assertEqual(recuperat, esperat)

    def test_sensor_sense_lectures_i_zero_json(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("V1", "V"))
        sistema.registrar("V1", 0)
        esperat = [{"sensor": "V1", "unitat": "V", "valor": 0.0}]
        with TemporaryDirectory() as directori:
            ruta = Path(directori) / "mixt.json"
            modul_json.desar_json(ruta, lectures_disponibles(sistema))
            recuperat = modul_json.llegir_json(ruta)
        self.assertEqual(recuperat, esperat)


# Exercici 4 - Repte opcional - Reproduir i corregir una errada
# Una funció de mitjana usa el divisor len(lectures) + 1 i retorna 0 per [].
# Reprodueix l'error per a [20, 24] abans de corregir-lo.
# Escriu mitjana_corregida(lectures) i quatre proves independents.
# Entrades i sortides esperades:
# [] → None, [0] → 0.0, [20, 24] → 22.0, [-2, 2] → 0.0.
# El domini d'entrada és una llista de nombres finits.
# Documenta en un comentari la causa de l'error del divisor i el cas buit.
# Sortida esperada per aquesta classe: 4 proves correctes, OK.
# TODO: reproducció, correcció i proves de regressió.

if __name__ == "__main__":
    comprovar_conversio()
    unittest.main(verbosity=2)

