puntos = [0, 15, 30, 40]

score_a = 0
score_b = 0

equipo_a_nombre = "Pablo / Gaspar"
equipo_b_nombre = "Nacho / Pini"

print("Simulador de marcador pádel")
print("Q = suma A | QQ = resta A")
print("P = suma B | PP = resta B")
print("X = salir")


def mostrar_marcador(a, b):
    if a >= 4 or b >= 4:
        if abs(a - b) >= 2:
            return "Game A" if a > b else "Game B"
        elif a == b:
            return "Deuce"
        elif a > b:
            return "Ventaja A"
        else:
            return "Ventaja B"
    else:
        return f"{puntos[a]} - {puntos[b]}"


while True:
    accion = input("Acción: ").lower()

    if accion == "q":
        score_a += 1
    elif accion == "qq":
        score_a = max(0, score_a - 1)
    elif accion == "p":
        score_b += 1
    elif accion == "pp":
        score_b = max(0, score_b - 1)
    elif accion == "x":
        break

    resultado = mostrar_marcador(score_a, score_b)
    print(resultado)

    if resultado == "Game A":
        print(f"🏆 GAME para {equipo_a_nombre}")
        print("---- NUEVO GAME ----")
        score_a = 0
        score_b = 0

    elif resultado == "Game B":
        print(f"🏆 GAME para {equipo_b_nombre}")
        print("---- NUEVO GAME ----")
        score_a = 0
        score_b = 0