"""Ejercicio 1 Sebastian Herrera"""

from abc import ABC, abstractmethod

class AgenteAutonomo(ABC):
    def __init__(self, id_agente: str, nivel_bateria: float):
        self.id_agente = id_agente
        self.nivel_bateria = nivel_bateria

    @abstractmethod
    def desplazarse(self, distancia_km: float):
        pass

    def consumir_bateria(self, porcentaje: float):
        descuento = self.nivel_bateria - porcentaje
        if descuento < 0.0:
            self.nivel_bateria = 0.0
        else:
            self.nivel_bateria = descuento

    def obtener_telemetria(self):
        return f"Agente [{self.id_agente}] | Batería: {self.nivel_bateria:.1f}%"

class DronAereo(AgenteAutonomo):
    def __init__(self, id_agente: str, nivel_bateria: float, altitud_max: float):
        super().__init__(id_agente, nivel_bateria)
        self.altitud_max = altitud_max

    def desplazarse(self, distancia_km: float):
        consumo = distancia_km * 5.0
        self.consumir_bateria(consumo)
        return (f"Dron [{self.id_agente}] volando a {distancia_km} km a una altitud de {self.altitud_max} m.")

class RoverTerrestre(AgenteAutonomo):
    def __init__(self, id_agente: str, nivel_bateria: float, traccion_4x4: bool):
        super().__init__(id_agente, nivel_bateria)
        self.traccion_4x4 = traccion_4x4

    def desplazarse(self, distancia_km: float):
        consumo = distancia_km * 2.0
        self.consumir_bateria(consumo)
        return f"Rover [{self.id_agente}] rodando a {distancia_km} km sobre el terreno."

def ejecutar_mision_flota(lista_agentes, distancia: float):
    for agente in lista_agentes:
        print(agente.desplazarse(distancia))
        print(agente.obtener_telemetria())

if __name__ == "__main__":
    print("==========================================")
    print("   PRUEBA DE INGENIERÍA: CONTRATOS DIGITALES Y POLIMORFISMO (ULA)   ")
    print("==========================================\n")

    # 1. VERIFICACIÓN DE CONTRATO ABSTRACTA (Instanciación directa prohibida)
    print("--- 1. VERIFICANDO PROTECCIÓN DE CLASE ABSTRACTA ---")
    try:
        agente_ilegal = AgenteAutonomo("AG-BASE", 100.0)
        print("ERROR: Python permitió instanciar una clase abstracta.")
    except TypeError as e:
        print(f"ÉXITO: El sistema bloqueó la instanciación de ABC -> {e}")

    # 2. INSTANCIACIÓN DE AGENTES CONCRETOS
    print("\n--- 2. CREANDO AGENTES DE LA FLOTA ---")
    dron_halcon = DronAereo("DRON-HALCON-01", 100.0, altitud_max=150.0)
    rover_explorer = RoverTerrestre("ROVER-MUCUBAJI-02", 100.0, traccion_4x4=True)

    # 3. VERIFICACIÓN DE TELEMETRÍA INICIAL
    print(dron_halcon.obtener_telemetria())
    print(rover_explorer.obtener_telemetria())

    # 4. EJECUCIÓN POLIMÓRFICA DE MISIÓN
    print("\n--- 3. DESPACHO POLIMÓRFICO DE MISIÓN (10.0 KM) ---")
    flota_lab = [dron_halcon, rover_explorer]
    ejecutar_mision_flota(flota_lab, distancia=10.0)