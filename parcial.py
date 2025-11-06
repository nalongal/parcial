#listas con los tiempos de juego semanales de los jugadores

#Cada sublista representa las horas jugadas semanalmente por un jugador

tiempos_juego = [
    [2,3,5,4,6,5,4], #1
    [1,0,2,1,3,2,1], #2
    [5,6,7,8,0,6,3], #3
    [7,1,7,8,9,6,3], #4
    [5,6,7,8,7,6,5]  #5
]


#Calcularemos el promedio de horas por jugador a la semana

promedios = []
for tiempos in tiempos_juego:
    promedio = sum(tiempos) / len(tiempos) #media aritmética
    promedios.append(promedio)
print("Promedios de horas de juego por semana por jugador:")
for i, promedio in enumerate(promedios):
    #usamos enumerate para obtener el índice del jugador
    print(f"Jugador {i+1}: {promedio:.2f} horas")


#Determinaremos el día más jugado(el de más horas) para cada jugador

dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
#recorremos cada jugador para encontrar su día más jugado
for i, tiempos in enumerate(tiempos_juego):
    #usamos max para encontrar la mayor cantidad de horas jugadas
    max_tiempo = max(tiempos)
    dia_mas_jugado = dias_semana[tiempos.index(max_tiempo)]
    print(f"Jugador {i+1} jugó más el {dia_mas_jugado} con {max_tiempo} horas.")


#Mostraremos los jugadores que jugaron entre 2 y 6 horas todos los días

jugadores_consistentes = []
for i, tiempos in enumerate(tiempos_juego):
    #usamos all para verificar la condición en todos los días
    if all(2 <= tiempo <= 6 for tiempo in tiempos):
        jugadores_consistentes.append(i+1)
print("Jugadores que jugaron entre 2 y 6 horas todos los días:")
for jugador in jugadores_consistentes:
    print(f"Jugador {jugador}")


#Calcularemos una lista con la variación diaria de horas

variaciones_diarias = []
for tiempos in tiempos_juego:
    variaciones = [0]  # Variación para el lunes
    for j in range(1, len(tiempos)):
        #usamos abs para obtener el valor absoluto de la variación
        variacion = abs(tiempos[j] - tiempos[j-1])
        variaciones.append(variacion)
    variaciones_diarias.append(variaciones)
print("Variaciones diarias de horas jugadas por jugador:")
for i, variaciones in enumerate(variaciones_diarias):
    print(f"Jugador {i+1}: {variaciones}")


#Mostraremos el jugador con mayor promedio semanal

max_promedio = max(promedios)
jugador_max_promedio = promedios.index(max_promedio) + 1
print(f"El jugador con mayor promedio semanal es el Jugador {jugador_max_promedio} con {max_promedio:.2f} horas.")

#Mostraremos el más irregular (mayor variación total)
max_variacion_total = 0
jugador_mas_irregular = 0
for i, variaciones in enumerate(variaciones_diarias):
    variacion_total = sum(variaciones)
    if variacion_total > max_variacion_total:
        max_variacion_total = variacion_total
        jugador_mas_irregular = i + 1
print(f"El jugador más irregular es el Jugador {jugador_mas_irregular} con una variación total de {max_variacion_total} horas.")




