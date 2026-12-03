import os
import tkinter as tk
from tkinter import font as tkfont, messagebox

try:
    from PIL import Image, ImageTk
    PIL_OK = True
except ImportError:
    PIL_OK = False

# HECHOS
HECHOS = {
    'aprender': {'valor': True},
    'relajarse': {'valor': True},
    'extrovertido': {'valor': True},
    'introvertido': {'valor': True},
    'constante': {'valor': True},
    'crear': {'valor': True},
    'fisico': {'valor': True},
    'tecnologia': {'valor': True},
    'convivir': {'valor': True},
    'tiempo_escaso': {'valor': 'poco'},
    'presupuesto_bajo': {'valor': 'poco'},
    'concentracion': {'valor': True},
    'naturaleza': {'valor': True},
    'artistico': {'valor': True},
    'tranquilidad': {'valor': True},
}

# Aca de que pones las imagenes de los pasatiempos pero que esten en la carpetita de imagenes
IMAGENES = {
    "Lectura": "imagenes/lectura.jpg",
    "Programación": "imagenes/programacion.jpg",
    "Yoga": "imagenes/yoga.jpg",
    "Meditación": "imagenes/meditacion.jpg",
    "Baile": "imagenes/baile.jpg",
    "Deportes grupales": "imagenes/deportes_grupales.jpg",
    "Jardinería": "imagenes/jardineria.jpg",
    "Aprender un idioma": "imagenes/aprender_idioma.jpg",
    "Tocar un instrumento": "imagenes/tocar_instrumento.jpg",
    "Pintura": "imagenes/pintura.jpg",
    "Manualidades": "imagenes/manualidades.jpg",
    "Correr": "imagenes/correr.jpg",
    "Nadar": "imagenes/nadar.jpg",
    "Robótica": "imagenes/robotica.jpg",
    "Juegos de mesa o cartas": "imagenes/juegos_mesa.jpg",
    "Voluntariado": "imagenes/voluntariado.jpg",
    "Puzzles": "imagenes/puzzles.jpg",
    "Caminar": "imagenes/caminar.jpg",
    "Dibujo": "imagenes/dibujo.jpg",
    "Ajedrez": "imagenes/ajedrez.jpg",
    "Rompecabezas": "imagenes/rompecabezas.jpg",
    "Senderismo": "imagenes/senderismo.jpg",
    "Escuchar música": "imagenes/escuchar_musica.jpg",
}

# FUNCIONES INSPECTORAS
def sugiere_aprender(resp): return resp == HECHOS['aprender']['valor']
def sugiere_relajarse(resp): return resp == HECHOS['relajarse']['valor']
def es_extrovertido(resp): return resp == HECHOS['extrovertido']['valor']
def es_introvertido(resp): return resp == HECHOS['introvertido']['valor']
def es_constante(resp): return resp == HECHOS['constante']['valor']
def le_gusta_crear(resp): return resp == HECHOS['crear']['valor']
def le_gusta_fisico(resp): return resp == HECHOS['fisico']['valor']
def le_gusta_tecnologia(resp): return resp == HECHOS['tecnologia']['valor']
def disfruta_convivir(resp): return resp == HECHOS['convivir']['valor']
def tiene_poco_tiempo(resp): return resp == HECHOS['tiempo_escaso']['valor']
def tiene_poco_dinero(resp): return resp == HECHOS['presupuesto_bajo']['valor']
def busca_concentracion(resp): return resp == HECHOS['concentracion']['valor']
def disfruta_naturaleza(resp): return resp == HECHOS['naturaleza']['valor']
def interes_artistico(resp): return resp == HECHOS['artistico']['valor']
def prefiere_tranquilidad(resp): return resp == HECHOS['tranquilidad']['valor']

# PREGUNTAS (número, texto, tipo)
#    sn = Sí/No   |   pm = Poco/Mucho
PREGUNTAS = [
    (1,  "¿Disfrutas aprender cosas nuevas?", "sn"),
    (2,  "¿Buscas relajarte?", "sn"),
    (3,  "¿Eres extrovertido?", "sn"),
    (4,  "¿Eres introvertido?", "sn"),
    (5,  "¿Eres constante?", "sn"),
    (6,  "¿Disfrutas crear?", "sn"),
    (7,  "¿Te gusta la actividad física?", "sn"),
    (8,  "¿Te interesa la tecnología?", "sn"),
    (9,  "¿Disfrutas convivir en grupo?", "sn"),
    (10, "¿Cuánto tiempo libre tienes?", "pm"),
    (11, "¿Cuánto presupuesto tienes?", "pm"),
    (12, "¿Buscas mejorar tu concentración?", "sn"),
    (13, "¿Disfrutas la naturaleza?", "sn"),
    (14, "¿Tienes interés artístico?", "sn"),
    (15, "¿Prefieres actividades tranquilas?", "sn"),
    (16, "¿Haces o te gustaría hacer ejercicio con frecuencia?", "sn"),
    (17, "¿Te gusta pasar tiempo al aire libre?", "sn"),
    (18, "¿Te gusta hacer cosas con tus manos?", "sn"),
    (19, "¿Prefieres hacer actividades con amigos o familia?", "sn"),
    (20, "¿Te gusta resolver acertijos o retos mentales?", "sn"),
]

# BASE DE REGLAS (se arma con las respuestas)
def construir_reglas(r):
    return [
        ("R1",  sugiere_aprender,       r[1],  ["Lectura", "Programación"],                  "disfrutas aprender cosas nuevas"),
        ("R2",  sugiere_relajarse,      r[2],  ["Yoga", "Meditación"],                       "buscas relajarte"),
        ("R3",  es_extrovertido,        r[3],  ["Baile", "Deportes grupales"],               "eres extrovertido"),
        ("R4",  es_introvertido,        r[4],  ["Lectura", "Jardinería"],                    "eres introvertido"),
        ("R5",  es_constante,           r[5],  ["Aprender un idioma", "Tocar un instrumento"], "eres constante"),
        ("R6",  le_gusta_crear,         r[6],  ["Pintura", "Manualidades"],                  "disfrutas crear"),
        ("R7",  le_gusta_fisico,        r[7],  ["Correr", "Nadar"],                          "te gusta la actividad física"),
        ("R8",  le_gusta_tecnologia,    r[8],  ["Programación", "Robótica"],                 "te interesa la tecnología"),
        ("R9",  disfruta_convivir,      r[9],  ["Juegos de mesa o cartas", "Voluntariado"],  "disfrutas convivir en grupo"),
        ("R10", tiene_poco_tiempo,      r[10], ["Puzzles"],                                  "tienes poco tiempo libre"),
        ("R11", tiene_poco_dinero,      r[11], ["Caminar", "Dibujo"],                        "tienes poco presupuesto"),
        ("R12", busca_concentracion,    r[12], ["Ajedrez", "Rompecabezas"],                  "buscas mejorar tu concentración"),
        ("R13", disfruta_naturaleza,    r[13], ["Senderismo", "Jardinería"],                 "disfrutas la naturaleza"),
        ("R14", interes_artistico,      r[14], ["Dibujo", "Escuchar música"],                "tienes interés artístico"),
        ("R15", prefiere_tranquilidad,  r[15], ["Lectura", "Meditación"],                    "prefieres actividades tranquilas"),
    ]

# MOTOR DE INFERENCIA
def reglas_disparadas(reglas):
    # se queda solo con las reglas cuya condición se cumple
    return list(filter(lambda r: r[1](r[2]), reglas))

def evaluar(reglas):
    # cada regla disparada suma 1 punto a sus actividades
    puntajes, razones = {}, {}
    for id_regla, _, _, actividades, motivo in reglas_disparadas(reglas):
        for act in actividades:
            puntajes[act] = puntajes.get(act, 0) + 1
            razones.setdefault(act, []).append((id_regla, motivo))
    return puntajes, razones

def ranking(puntajes, n=3):
    # ordena de mayor a menor puntaje y toma las n mejores
    return sorted(puntajes, key=lambda a: (-puntajes[a], a))[:n]

def recomendar(r):
    # preguntas de apoyo: refuerzan hechos existentes
    r[7]  = r[7]  or r[16]
    r[13] = r[13] or r[17]
    r[6]  = r[6]  or r[18]
    r[9]  = r[9]  or r[19]
    r[12] = r[12] or r[20]

    puntajes, razones = evaluar(construir_reglas(r))
    return puntajes, razones, ranking(puntajes)

# DESCRIPCIÓN EN TEXTO (convierte las reglas cumplidas en un enunciado)
def unir(frases):
    return frases[0] if len(frases) == 1 else ", ".join(frases[:-1]) + " y " + frases[-1]

def descripcion(act, razones, corta=False):
    perfil = unir([motivo for _, motivo in razones[act]])
    if corta:
        return f"Se nota que {perfil}, por eso {act} va contigo."
    return (f"Por tus respuestas, se nota que {perfil}. "
            f"Por eso {act} es la actividad que mejor encaja con tu forma de ser.")

# 6. INTERFAZ GRÁFICA
FONDO      = "#f3ecfb"
TARJETA    = "#ffffff"
MORADO     = "#7c3aed"
MORADO_OSC = "#4c1d95"
LAVANDA    = "#ddd0f5"
SELECCION  = "#b794f4"
TEXTO      = "#2e1065"

def cargar_imagen(origen, ancho=300, alto=190):
    """Carga una imagen desde la carpeta 'imagenes'. Devuelve None si no se puede."""
    if not (PIL_OK and origen):
        return None
    try:
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), origen)
        img = Image.open(ruta).convert("RGB")
        img.thumbnail((ancho, alto))
        return ImageTk.PhotoImage(img)
    except Exception:
        return None

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Experto: Recomendación de Pasatiempos")
        self.geometry("720x720")
        self.configure(bg=FONDO)

        self.fuente = "Poppins" if "Poppins" in tkfont.families() else "Segoe UI"

        # Sin respuesta al inicio: nada queda seleccionado
        self.vars = {n: tk.StringVar(value="") for n, _, _ in PREGUNTAS}
        self.crear_widgets()

    def f(self, tam, estilo="normal"):
        return (self.fuente, tam, estilo)

    def crear_widgets(self):
        tk.Label(self, text="¿Qué pasatiempo va contigo?", font=self.f(20, "bold"),
                 bg=FONDO, fg=MORADO_OSC).pack(pady=(14, 0))
        tk.Label(self, text="Responde todas las preguntas con los botones",
                 font=self.f(10), bg=FONDO, fg=TEXTO).pack(pady=(0, 8))

        # Botones abajo (se empacan antes para que siempre se vean)
        botones = tk.Frame(self, bg=FONDO)
        botones.pack(side="bottom", pady=12)
        tk.Button(botones, text="Obtener recomendación", command=self.obtener,
                  bg=MORADO, fg="white", activebackground=MORADO_OSC,
                  activeforeground="white", font=self.f(11, "bold"),
                  relief="flat", padx=18, pady=7, cursor="hand2").pack(side="left")
        tk.Button(botones, text="Limpiar", command=self.limpiar,
                  bg=LAVANDA, fg=TEXTO, activebackground=SELECCION,
                  font=self.f(11), relief="flat", padx=18, pady=7,
                  cursor="hand2").pack(side="left", padx=8)

        # Preguntas con scroll
        cuerpo = tk.Frame(self, bg=FONDO)
        cuerpo.pack(fill="both", expand=True, padx=20)
        canvas = tk.Canvas(cuerpo, bg=FONDO, highlightthickness=0)
        barra = tk.Scrollbar(cuerpo, orient="vertical", command=canvas.yview)
        lista = tk.Frame(canvas, bg=FONDO)
        lista.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        ventana = canvas.create_window((0, 0), window=lista, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(ventana, width=e.width))
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.bind_all("<MouseWheel>",
                      lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))

        for n, texto, tipo in PREGUNTAS:
            fila = tk.Frame(lista, bg=TARJETA, highlightbackground=LAVANDA,
                            highlightthickness=1)
            fila.pack(fill="x", pady=3, padx=(0, 6))
            tk.Label(fila, text=f"{n}. {texto}", font=self.f(10), bg=TARJETA, fg=TEXTO,
                     wraplength=380, justify="left", anchor="w"
                     ).pack(side="left", padx=10, pady=8, fill="x", expand=True)

            opciones = [("Sí", "si"), ("No", "no")] if tipo == "sn" \
                else [("Poco", "poco"), ("Mucho", "mucho")]
            for etiqueta, valor in reversed(opciones):
                tk.Radiobutton(fila, text=etiqueta, value=valor, variable=self.vars[n],
                               indicatoron=0, width=7, font=self.f(9, "bold"),
                               bg=LAVANDA, fg=TEXTO, selectcolor=SELECCION,
                               activebackground=SELECCION, activeforeground=TEXTO,
                               relief="flat", bd=0, pady=4, cursor="hand2"
                               ).pack(side="right", padx=3, pady=6)

    def obtener(self):
        # valida que todas estén contestadas
        faltan = [n for n, _, _ in PREGUNTAS if not self.vars[n].get()]
        if faltan:
            messagebox.showwarning(
                "Faltan respuestas",
                "Responde todas las preguntas.\nTe falta(n): " + ", ".join(map(str, faltan)))
            return

        r = {}
        for n, _, tipo in PREGUNTAS:
            valor = self.vars[n].get()
            r[n] = (valor == "si") if tipo == "sn" else valor

        puntajes, razones, top = recomendar(r)
        self.mostrar_aviso(puntajes, razones, top)

    def mostrar_aviso(self, puntajes, razones, top):
        win = tk.Toplevel(self)
        win.title("Tus pasatiempos recomendados")
        win.configure(bg=FONDO)
        win.geometry("560x820")
        win.transient(self)
        win.grab_set()
        win._imagenes = []   # evita que Tk borre las imágenes

        tk.Label(win, text="Tus pasatiempos recomendados", font=self.f(16, "bold"),
                 bg=FONDO, fg=MORADO_OSC).pack(pady=(14, 8))

        if not top:
            tk.Label(win, text="No se encontraron recomendaciones con tus respuestas.",
                     font=self.f(10), bg=FONDO, fg=TEXTO).pack(pady=20)
            tk.Button(win, text="Cerrar", command=win.destroy, bg=MORADO, fg="white",
                      font=self.f(10, "bold"), relief="flat", padx=16, pady=6).pack()
            return

        # ---------- Opción 1 destacada ----------
        ganador = top[0]
        destacada = tk.Frame(win, bg=MORADO)
        destacada.pack(fill="x", padx=18, pady=(0, 8))

        img = cargar_imagen(IMAGENES.get(ganador, ""))
        if img:
            win._imagenes.append(img)
            tk.Label(destacada, image=img, bg=MORADO).pack(pady=(14, 6))

        tk.Label(destacada, text=f"1. {ganador}", font=self.f(18, "bold"),
                 bg=MORADO, fg="white").pack()
        tk.Label(destacada, text=f"{puntajes[ganador]} coincidencias con tu perfil",
                 font=self.f(10), bg=MORADO, fg="#eadcff").pack(pady=(0, 14))

        # ---------- Opciones 2 y 3 ----------
        for i, act in enumerate(top[1:], 2):
            fila = tk.Frame(win, bg=TARJETA, highlightbackground=LAVANDA, highlightthickness=1)
            fila.pack(fill="x", padx=18, pady=3)
            tk.Label(fila, text=f"{i}. {act}", font=self.f(12, "bold"),
                     bg=TARJETA, fg=MORADO_OSC).pack(anchor="w", padx=12, pady=(8, 0))
            tk.Label(fila, text=descripcion(act, razones, corta=True),
                     font=self.f(9), bg=TARJETA, fg=TEXTO, justify="left",
                     wraplength=480, anchor="w").pack(anchor="w", padx=12, pady=(0, 8))

        # ---------- Retroalimentación ----------
        empatados = list(filter(lambda a: puntajes[a] == puntajes[ganador] and a != ganador, puntajes))
        retro = tk.Frame(win, bg=TARJETA, highlightbackground=LAVANDA, highlightthickness=1)
        retro.pack(fill="x", padx=18, pady=(10, 8))
        tk.Label(retro, text="Retroalimentación", font=self.f(12, "bold"),
                 bg=TARJETA, fg=MORADO).pack(anchor="w", padx=12, pady=(8, 2))
        texto = descripcion(ganador, razones)
        if empatados:
            texto += (f"\n\nEmpató en puntaje con: {', '.join(empatados)}. "
                      f"Se desempató por orden alfabético.")
        tk.Label(retro, text=texto, font=self.f(10), bg=TARJETA, fg=TEXTO,
                 justify="left", wraplength=480, anchor="w"
                 ).pack(anchor="w", padx=12, pady=(0, 10))

        tk.Button(win, text="Cerrar", command=win.destroy, bg=MORADO, fg="white",
                  activebackground=MORADO_OSC, activeforeground="white",
                  font=self.f(10, "bold"), relief="flat", padx=20, pady=6,
                  cursor="hand2").pack(pady=(4, 12))

    def limpiar(self):
        for var in self.vars.values():
            var.set("")


if __name__ == "__main__":
    App().mainloop()