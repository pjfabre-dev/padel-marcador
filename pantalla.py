import tkinter as tk

# ------------------------
# VARIABLES
# ------------------------

equipo_a_nombre = ""
equipo_b_nombre = ""

puntos = [0, 15, 30, 40]
score_a = 0
score_b = 0

games_a = 0
games_b = 0

# ------------------------
# LÓGICA
# ------------------------


def mostrar_marcador(a, b):
    # 👉 SI HAY PUNTO DE ORO
    if punto_oro:
        if a >= 3 and b >= 3:
            if a == b:
                return "Punto de oro"
            elif a == b + 1:
                return "Game A"
            elif b == a + 1:
                return "Game B"

    # 👉 LÓGICA NORMAL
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

# ------------------------
# INICIAR PARTIDO
# ------------------------


def iniciar_partido():
    global equipo_a_nombre, equipo_b_nombre, sets, punto_oro

    equipo_a_nombre = entrada_a.get()
    equipo_b_nombre = entrada_b.get()

    sets = sets_var.get()
    punto_oro = punto_oro_var.get()

    print("CONFIG:")
    print("Sets:", sets)
    print("Punto de oro:", punto_oro)

    if equipo_a_nombre == "" or equipo_b_nombre == "":
        return

    pantalla_inicio.pack_forget()
    pantalla_juego.pack(fill="both", expand=True)

    actualizar_pantalla()

# ------------------------
# JUEGO
# ------------------------


def actualizar_pantalla():
    resultado = mostrar_marcador(score_a, score_b)

    games_label.config(text=f"{games_a} - {games_b}")

    marcador_label.config(text=resultado)
    equipos_label.config(text=f"{equipo_a_nombre} vs {equipo_b_nombre}")

    if resultado == "Game A":
        estado_label.config(
            text=f"🏆 GAME {equipo_a_nombre}",
            fg="lime"
        )

    elif resultado == "Game B":
        estado_label.config(
            text=f"🏆 GAME {equipo_b_nombre}",
            fg="lime"
        )

    elif resultado == "Punto de oro":
        estado_label.config(
            text="🔥 PUNTO DE ORO",
            fg="orange"
        )

    else:
        estado_label.config(text="")

def tecla(event):
    global score_a, score_b

    if event.char == "q":
        score_a += 1
    elif event.char == "a":
        score_a = max(0, score_a - 1)
    elif event.char == "p":
        score_b += 1
    elif event.char == "l":
        score_b = max(0, score_b - 1)

    resultado = mostrar_marcador(score_a, score_b)

    global games_a, games_b

    if resultado == "Game A":
        games_a += 1
        score_a = 0
        score_b = 0
    elif resultado == "Game B":
        games_b += 1
        score_a = 0
        score_b = 0

    actualizar_pantalla()


# ------------------------
# INTERFAZ
# ------------------------

ventana = tk.Tk()
ventana.title("Padel")
ventana.geometry("1000x600")
ventana.configure(bg="black")

ventana.bind("<Key>", tecla)

# ------------------------
# PANTALLA INICIO
# ------------------------

pantalla_inicio = tk.Frame(ventana, bg="black")

titulo_inicio = tk.Label(
    pantalla_inicio,
    text="INICIAR PARTIDO",
    font=("Arial", 30),
    fg="white",
    bg="black"
)
titulo_inicio.pack(pady=40)

entrada_a = tk.Entry(pantalla_inicio, font=("Arial", 20))
entrada_a.pack(pady=10)
entrada_a.insert(0, "Equipo A")

entrada_b = tk.Entry(pantalla_inicio, font=("Arial", 20))
entrada_b.pack(pady=10)
entrada_b.insert(0, "Equipo B")

def iniciar_partido():
    global equipo_a_nombre, equipo_b_nombre, sets, punto_oro

    equipo_a_nombre = entrada_a.get()
    equipo_b_nombre = entrada_b.get()

    sets = sets_var.get()
    punto_oro = punto_oro_var.get()

    print("CONFIG:")
    print("Sets:", sets)
    print("Punto de oro:", punto_oro)

    if equipo_a_nombre == "" or equipo_b_nombre == "":
        return

    pantalla_inicio.pack_forget()
    pantalla_juego.pack(fill="both", expand=True)

    actualizar_pantalla()

    # SETS
sets_var = tk.StringVar(value="1")

tk.Label(pantalla_inicio, text="Sets:", fg="white", bg="black").pack()
tk.OptionMenu(pantalla_inicio, sets_var, "1", "3", "5").pack(pady=5)

# PUNTO DE ORO
punto_oro_var = tk.BooleanVar()

tk.Checkbutton(
    pantalla_inicio,
    text="Punto de oro",
    variable=punto_oro_var,
    fg="white",
    bg="black",
    selectcolor="black"
).pack(pady=5)

boton_inicio = tk.Button(
    pantalla_inicio,
    text="COMENZAR",
    font=("Arial", 20),
    command=iniciar_partido
)
boton_inicio.pack(pady=30)

pantalla_inicio.pack(fill="both", expand=True)

# ------------------------
# PANTALLA JUEGO
# ------------------------

pantalla_juego = tk.Frame(ventana, bg="black")

equipos_label = tk.Label(
    pantalla_juego,
    text="",
    font=("Arial", 24),
    fg="white",
    bg="black"
)
equipos_label.pack(pady=20)

games_label = tk.Label(
    pantalla_juego,
    text="0 - 0",
    font=("Arial", 30),
    fg="white",
    bg="black"
)
games_label.pack(pady=10)

marcador_label = tk.Label(
    pantalla_juego,
    text="0 - 0",
    font=("Arial", 80),
    fg="lime",
    bg="black"
)
marcador_label.pack(pady=40)

estado_label = tk.Label(
    pantalla_juego,
    text="",
    font=("Arial", 24),
    fg="yellow",
    bg="black"
)
estado_label.pack(pady=20)

ventana.mainloop()