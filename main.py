import random

# CLASE ENTRENADOR
class Entrenador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.victorias = 0
        self.derrotas = 0
    
    def agregar_victoria(self):
        self.victorias += 1
    
    def agregar_derrota(self):
        self.derrotas += 1
    
    def __str__(self):
        return f"{self.nombre} (Victorias: {self.victorias}, Derrotas: {self.derrotas})"

# CLASE POKEMON
class Pokemon:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ataque_max = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_actual = self.vida_max
    
    def recuperar(self):
        self.vida_actual = self.vida_max
        print(f"{self.nombre} ha recuperado toda su vida!")
    
    def atacar(self, es_jugador=True):
        if es_jugador:
            return random.randint(int(self.ataque_max * 0.7), self.ataque_max)
        else:
            return random.randint(0, self.ataque_max)
    
    def defender(self, ataque):
        dado = random.randint(1, 6)
        
        if dado == 6:
            return True, 0  # Esquivó el ataque
        
        self.vida_actual -= ataque
        if self.vida_actual < 0:
            self.vida_actual = 0
        
        return False, ataque  # Recibió el ataque
    
    def esta_derrotado(self):
        return self.vida_actual <= 0
    
    def mostrar_estadisticas(self):
        return f"{self.nombre} - Vida: {self.vida_actual}/{self.vida_max} | Ataque: {self.ataque_max}"

# FUNCIONES DEL JUEGO
def crear_entrenador_pokemon(numero):
    print(f"\n--- CREANDO ENTRENADOR {numero} ---")
    nombre_entrenador = input("Nombre del entrenador: ")
    nombre_pokemon = input("Nombre del pokemon: ")
    
    entrenador = Entrenador(nombre_entrenador)
    pokemon = Pokemon(nombre_pokemon)
    
    return entrenador, pokemon

def simular_batalla(entrenador1, pokemon1, entrenador2, pokemon2):
    print(f"\n=== COMIENZA LA BATALLA ===")
    print(f"{entrenador1.nombre} con {pokemon1.nombre}")
    print(f"VS")
    print(f"{entrenador2.nombre} con {pokemon2.nombre}")
    print(f"Estadísticas del rival: Vida {pokemon2.vida_max}, Ataque {pokemon2.ataque_max}")
    
    turno = 1
    while not pokemon1.esta_derrotado() and not pokemon2.esta_derrotado():
        print(f"\n--- TURNO {turno} ---")
        
        # Turno del jugador
        input("Presiona Enter para atacar...")
        ataque_jugador = pokemon1.atacar(es_jugador=True)
        print(f"¡{pokemon1.nombre} ataca con {ataque_jugador} puntos!")
        
        esquivo, danio = pokemon2.defender(ataque_jugador)
        if esquivo:
            print("¡El rival esquivó el ataque!")
        else:
            print(f"¡El rival recibe {danio} puntos de daño!")
            print(f"Vida del rival: {pokemon2.vida_actual}/{pokemon2.vida_max}")
        
        if pokemon2.esta_derrotado():
            break
        
        # Turno del rival
        print("\n¡Turno del rival!")
        ataque_rival = pokemon2.atacar(es_jugador=False)
        print(f"¡{pokemon2.nombre} ataca con {ataque_rival} puntos!")
        
        esquivo, danio = pokemon1.defender(ataque_rival)
        if esquivo:
            print("¡Esquivaste el ataque!")
        else:
            print(f"¡Recibes {danio} puntos de daño!")
            print(f"Tu vida: {pokemon1.vida_actual}/{pokemon1.vida_max}")
        
        turno += 1
    
    # Determinar ganador
    if pokemon1.esta_derrotado():
        ganador = entrenador2
        pokemon_ganador = pokemon2
        perdedor = entrenador1
        entrenador2.agregar_victoria()
        entrenador1.agregar_derrota()
    else:
        ganador = entrenador1
        pokemon_ganador = pokemon1
        perdedor = entrenador2
        entrenador1.agregar_victoria()
        entrenador2.agregar_derrota()
    
    print(f"\n=== FIN DE LA BATALLA ===")
    print(f"¡{ganador.nombre} y {pokemon_ganador.nombre} son los ganadores!")
    print(f"La batalla duró {turno} turnos")
    
    return ganador, pokemon_ganador

def mostrar_estadisticas(entrenador, pokemon, total_batallas):
    print(f"\n=== ESTADÍSTICAS ===")
    print(f"Entrenador: {entrenador.nombre}")
    print(f"Pokemon: {pokemon.mostrar_estadisticas()}")
    print(f"Victorias: {entrenador.victorias}")
    print(f"Derrotas: {entrenador.derrotas}")
    
    if total_batallas > 0:
        porcentaje_victorias = (entrenador.victorias / total_batallas) * 100
        print(f"Porcentaje de victorias: {porcentaje_victorias:.1f}%")

def main():
    print("=== JUEGO DE PELEA POKEMON ===")
    print("Por: [Tu Nombre]")
    print("=" * 40)
    
    # Crear jugador principal
    entrenador_jugador, pokemon_jugador = crear_entrenador_pokemon(1)
    print(f"\n¡Bienvenido {entrenador_jugador.nombre}!")
    print(f"Tu pokemon {pokemon_jugador.nombre} tiene:")
    print(f"- Vida máxima: {pokemon_jugador.vida_max}")
    print(f"- Ataque máximo: {pokemon_jugador.ataque_max}")
    
    total_batallas = 0
    
    # Menú principal
    while True:
        print(f"\n{'=' * 40}")
        print("MENÚ PRINCIPAL")
        print(f"{'=' * 40}")
        print(f"Entrenador: {entrenador_jugador.nombre}")
        print(f"Pokemon: {pokemon_jugador.mostrar_estadisticas()}")
        print(f"Batallas: {total_batallas} | Victorias: {entrenador_jugador.victorias}")
        print(f"{'=' * 40}")
        print("1. PELEAR")
        print("2. VER ESTADÍSTICAS")
        print("3. SALIR DEL JUEGO")
        print(f"{'=' * 40}")
        
        opcion = input("Selecciona una opción (1-3): ").strip()
        
        if opcion == "1":
            # Crear rival y pelear
            entrenador_rival, pokemon_rival = crear_entrenador_pokemon(2)
            
            # Recuperar vida del pokemon del jugador
            pokemon_jugador.recuperar()
            
            # Simular batalla
            ganador, pokemon_ganador = simular_batalla(
                entrenador_jugador, pokemon_jugador,
                entrenador_rival, pokemon_rival
            )
            
            total_batallas += 1
            
            # Preguntar si quiere continuar
            continuar = input("\n¿Quieres seguir jugando? (s/n): ").lower().strip()
            if continuar != 's':
                break
                
        elif opcion == "2":
            mostrar_estadisticas(entrenador_jugador, pokemon_jugador, total_batallas)
            input("\nPresiona Enter para continuar...")
            
        elif opcion == "3":
            break
            
        else:
            print("Opción no válida. Por favor, elige 1, 2 o 3.")
    
    # Mostrar resumen final
    print(f"\n{'=' * 50}")
    print("RESUMEN FINAL DEL JUEGO")
    print(f"{'=' * 50}")
    print(f"Entrenador: {entrenador_jugador.nombre}")
    print(f"Pokemon: {pokemon_jugador.nombre}")
    print(f"Estadísticas finales de {pokemon_jugador.nombre}:")
    print(f"  - Vida máxima: {pokemon_jugador.vida_max}")
    print(f"  - Ataque máximo: {pokemon_jugador.ataque_max}")
    print(f"Resultados:")
    print(f"  - Total de batallas: {total_batallas}")
    print(f"  - Victorias: {entrenador_jugador.victorias}")
    print(f"  - Derrotas: {entrenador_jugador.derrotas}")
    
    if total_batallas > 0:
        efectividad = (entrenador_jugador.victorias / total_batallas) * 100
        print(f"  - Efectividad: {efectividad:.1f}%")
    
    print(f"\n¡Gracias por jugar!")
    print(f"{'=' * 50}")

# Ejecutar el juego
if __name__ == "__main__":
    main()