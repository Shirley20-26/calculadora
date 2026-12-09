import os
import re
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView


def boton(texto, accion):
    b = Button(
        text=texto,
        font_size=32,
        background_normal="",
        background_color=(1, 1, 1, 1),
        color=(0, 0, 0, 1),
    )
    b.bind(on_release=lambda x: accion(texto))
    return b


class Calculadora(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", spacing=4, padding=4, **kwargs)
        self.pantalla = Label(
            text="", font_size=48, size_hint_y=0.2, halign="right", valign="middle"
        )
        self.pantalla.bind(size=lambda i, v: setattr(i, "text_size", v))
        self.add_widget(self.pantalla)

        grid = GridLayout(cols=4, spacing=4)
        for t in ["7", "8", "9", "/", "4", "5", "6", "*", "1", "2", "3", "-", "0", ".", "=", "+"]:
            grid.add_widget(boton(t, self.pulsar))
        self.add_widget(grid)

        fila = BoxLayout(size_hint_y=0.15, spacing=4)
        fila.add_widget(boton("C", self.pulsar))
        fila.add_widget(boton("Historial", self.pulsar))
        self.add_widget(fila)

    def ruta(self):
        return os.path.join(App.get_running_app().user_data_dir, "historial.txt")

    def pulsar(self, texto):
        if self.pantalla.text == "Error":
            self.pantalla.text = ""
        if texto == "C":
            self.pantalla.text = ""
        elif texto == "=":
            self.calcular()
        elif texto == "Historial":
            self.mostrar()
        else:
            self.pantalla.text += texto

    def calcular(self):
        expr = self.pantalla.text
        if not expr:
            return
        try:
            limpia = re.sub(r"(?<![\d.])0+(?=\d)", "", expr)
            resultado = eval(limpia)
            if isinstance(resultado, float):
                resultado = round(resultado, 10)
                if resultado.is_integer():
                    resultado = int(resultado)
            with open(self.ruta(), "a", encoding="utf-8") as f:
                f.write(expr + " = " + str(resultado) + "\n")
            self.pantalla.text = str(resultado)
        except Exception:
            self.pantalla.text = "Error"

    def mostrar(self):
        try:
            with open(self.ruta(), "r", encoding="utf-8") as f:
                contenido = f.read() or "Sin historial"
        except Exception:
            contenido = "Sin historial"
        etiqueta = Label(text=contenido, size_hint_y=None, halign="left", valign="top")
        etiqueta.bind(width=lambda i, w: setattr(i, "text_size", (w, None)))
        etiqueta.bind(texture_size=lambda i, v: setattr(i, "height", v[1]))
        scroll = ScrollView()
        scroll.add_widget(etiqueta)
        Popup(title="Historial", content=scroll, size_hint=(0.9, 0.9)).open()


class CalculadoraApp(App):
    def build(self):
        return Calculadora()
