#Pedro Aparicio Herrera - 250243


# Candidatos y total de alumnos votantes
candidatos = ["Hugo", "Paco", "Luis"]
Alumnos_votantes = 15


#contar los votos
conteo = {candidato: 0 for candidato in candidatos}

print("=== VOTACIONES ===")
print("Candidatos: Hugo, Paco, Luis\n")

# Se piden los votos de cada alumno
for i in range(1, Alumnos_votantes + 1):
    while True:
        voto = input(f"Alumno {i}, vota por un candidato: ").capitalize()
        if voto in candidatos:
            conteo[voto] += 1
            break
        else:
            print("❌ Candidato no válido. Intenta de nuevo (Hugo, Paco o Luis).")

# resultados por cantidad de votos
resultados = sorted(conteo.items(), key=lambda x: x[1], reverse=True)


# Mostrar resultados de la votacion
print("⭐  RESULTADOS DE LA VOTACIÓN ⭐ ")
for i, (candidato, cantidad) in enumerate(resultados):
    porcentaje = (cantidad / Alumnos_votantes) * 100
    if i == 0:
        puesto = "Jefe de grupo (1er lugar)🏆"
    elif i == 1:
        puesto = "Tesorero (2do lugar)🏅"
    else:
        puesto = "Gracias por participar (3er lugar) 🤝 "
    
    print(f"{candidato}: {puesto}, {cantidad} votos ({porcentaje:.2f}%)")




