#!/usr/bin/env python3

import os
import subprocess
import urllib.request
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QFrame,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QScrollArea,
    QProgressBar,
    QSizePolicy,
)
from PySide6.QtGui import QPixmap, QPainter, QColor, QFont, QBrush
from PySide6.QtCore import Qt, QThread, Signal


# =========================================================
# DESCARGA DE ICONOS DESDE LA WEB
# =========================================================
CARPETA_ICONOS = "iconos"

def inicializar_iconos():
    if not os.path.exists(CARPETA_ICONOS):
        os.makedirs(CARPETA_ICONOS)

    urls_iconos = {
        "krita.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/Calligrakrita-base.svg/120px-Calligrakrita-base.svg.png",
        "inkscape.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Inkscape_Logo.svg/120px-Inkscape_Logo.svg.png",
        "gimp.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/45/The_GIMP_icon_-_gnome.svg/120px-The_GIMP_icon_-_gnome.svg.png",
        "kdenlive.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Kdenlive_icon.svg/120px-Kdenlive_icon.svg.png",
        "obs-studio.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/OBS_Studio_Logo.svg/120px-OBS_Studio_Logo.svg.png",
        "blender.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/Blender_logo_no_text.svg/120px-Blender_logo_no_text.svg.png",
        "steam.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/83/Steam_icon_logo.svg/120px-Steam_icon_logo.svg.png",
        "luanti.png": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Minetest_icon.svg/120px-Minetest_icon.svg.png",
    }

    opener = urllib.request.build_opener()
    opener.addheaders = [('User-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
    urllib.request.install_opener(opener)

    for archivo, url in urls_iconos.items():
        ruta = os.path.join(CARPETA_ICONOS, archivo)
        if not os.path.exists(ruta):
            try:
                urllib.request.urlretrieve(url, ruta)
            except Exception as e:
                pass


def cargar_icono(nombre_archivo, texto_alternativo, color_respaldo, tam=76):
    ruta = os.path.join(CARPETA_ICONOS, nombre_archivo)
    pixmap = QPixmap(ruta)

    if not pixmap.isNull():
        return pixmap.scaled(
            tam, tam, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )

    respaldo = QPixmap(tam, tam)
    respaldo.fill(Qt.transparent)

    pintor = QPainter(respaldo)
    pintor.setRenderHint(QPainter.Antialiasing)
    pintor.setPen(Qt.NoPen)
    pintor.setBrush(QBrush(QColor(color_respaldo)))
    pintor.drawEllipse(0, 0, tam, tam)

    pintor.setPen(QColor("#ffffff"))
    fuente = QFont("Segoe UI", int(tam * 0.38), QFont.Bold)
    pintor.setFont(fuente)
    pintor.drawText(respaldo.rect(), Qt.AlignCenter, texto_alternativo[:1].upper())
    pintor.end()

    return respaldo


# =========================================================
# TEMAS (QSS)
# =========================================================

TEMA_CLARO = """
QWidget { background-color: #ffffff; color: #111111; font-family: "Segoe UI", sans-serif; }
QLabel#titulo { color: #111111; }
QFrame#subrayado { background-color: #2e7d32; border: none; border-radius: 1px; }
QLabel#subtitulo { color: #5a5a5a; font-size: 12px; font-style: italic; }
QLabel#categoria { color: #111111; font-size: 16px; font-weight: 700; padding-bottom: 4px; border-bottom: 2px solid #2e7d32; margin-top: 14px; }
QFrame#tarjeta_app { background-color: #ffffff; border: 2px solid #c0c0c0; border-radius: 12px; }
QFrame#tarjeta_app[resaltado="true"] { background-color: #f2f2f2; border: 2px solid #7a7a7a; }
QLabel#nombre_app_tarjeta { color: #111111; font-size: 18px; font-weight: 900; }
QLabel#desc_corta_app { color: #111111; font-size: 12px; font-weight: 700; }
QLabel#desc_larga_app { color: #4f4f4f; font-size: 11px; }
QPushButton#boton_tema { background-color: transparent; color: #111111; font-size: 16px; padding: 4px; border: 2px solid #000000; border-radius: 17px; }
QPushButton#boton_tema:hover { background-color: #f0f0f0; }
QScrollArea { border: none; background: transparent; }
QScrollArea > QWidget > QWidget { background: transparent; }
QLabel#aviso { background-color: #ffffff; color: #111111; border: 1px solid #000000; border-radius: 8px; padding: 8px 10px; font-size: 12px; }
QWidget#capa_carga { background-color: rgba(255, 255, 255, 235); }
QFrame#tarjeta_carga { background-color: #ffffff; border: 2px solid #000000; border-radius: 12px; }
QLabel#mensaje_carga { color: #111111; font-size: 14px; font-weight: bold; }
QProgressBar { border: 2px solid #2e7d32; border-radius: 5px; background-color: #f0f0f0; max-height: 8px; }
QProgressBar::chunk { background-color: #2e7d32; border-radius: 3px; }
"""

TEMA_OSCURO = """
QWidget { background-color: #121212; color: #eaeaea; font-family: "Segoe UI", sans-serif; }
QLabel#titulo { color: #f2f2f2; }
QFrame#subrayado { background-color: #66bb6a; border: none; border-radius: 1px; }
QLabel#subtitulo { color: #a5a5a5; font-size: 12px; font-style: italic; }
QLabel#categoria { color: #f2f2f2; font-size: 16px; font-weight: 700; padding-bottom: 4px; border-bottom: 2px solid #66bb6a; margin-top: 14px; }
QFrame#tarjeta_app { background-color: #1b1b1b; border: 2px solid #444444; border-radius: 12px; }
QFrame#tarjeta_app[resaltado="true"] { background-color: #282828; border: 2px solid #9e9e9e; }
QLabel#nombre_app_tarjeta { color: #f5f5f5; font-size: 18px; font-weight: 900; }
QLabel#desc_corta_app { color: #f5f5f5; font-size: 12px; font-weight: 700; }
QLabel#desc_larga_app { color: #b5b5b5; font-size: 11px; }
QPushButton#boton_tema { background-color: transparent; color: #f2f2f2; font-size: 16px; padding: 4px; border: 2px solid #f2f2f2; border-radius: 17px; }
QPushButton#boton_tema:hover { background-color: #1e1e1e; }
QScrollArea { border: none; background: transparent; }
QScrollArea > QWidget > QWidget { background: transparent; }
QLabel#aviso { background-color: #1b1b1b; color: #eaeaea; border: 1px solid #f2f2f2; border-radius: 8px; padding: 8px 10px; font-size: 12px; }
QWidget#capa_carga { background-color: rgba(18, 18, 18, 235); }
QFrame#tarjeta_carga { background-color: #1b1b1b; border: 2px solid #f2f2f2; border-radius: 12px; }
QLabel#mensaje_carga { color: #f5f5f5; font-size: 14px; font-weight: bold; }
QProgressBar { border: 2px solid #66bb6a; border-radius: 5px; background-color: #1e1e1e; max-height: 8px; }
QProgressBar::chunk { background-color: #66bb6a; border-radius: 3px; }
"""

# =========================================================
# Clases base (Hilos y Capa de Carga)
# =========================================================

class HiloInstalacion(QThread):
    finalizado = Signal(bool, str)

    def __init__(self, funcion_trabajo, *args, **kwargs):
        super().__init__()
        self.funcion_trabajo = funcion_trabajo
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            self.funcion_trabajo(*self.args, **self.kwargs)
            self.finalizado.emit(True, "")
        except Exception as error:
            self.finalizado.emit(False, str(error))


class CapaCarga(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("capa_carga")
        self.setAttribute(Qt.WA_StyledBackground, True)

        layout_externo = QVBoxLayout(self)
        layout_externo.setAlignment(Qt.AlignCenter)

        tarjeta = QFrame()
        tarjeta.setObjectName("tarjeta_carga")
        tarjeta.setAttribute(Qt.WA_StyledBackground, True)
        tarjeta.setFixedWidth(260)

        layout = QVBoxLayout(tarjeta)
        layout.setContentsMargins(26, 26, 26, 26)
        layout.setSpacing(16)

        self.mensaje = QLabel("Instalando...")
        self.mensaje.setObjectName("mensaje_carga")
        self.mensaje.setAlignment(Qt.AlignCenter)
        self.mensaje.setWordWrap(True)
        layout.addWidget(self.mensaje)

        self.barra = QProgressBar()
        self.barra.setRange(0, 0)
        self.barra.setTextVisible(False)
        self.barra.setFixedHeight(8)
        layout.addWidget(self.barra)

        layout_externo.addWidget(tarjeta)
        self.hide()

    def mostrar(self, texto):
        self.mensaje.setText(texto)
        if self.parentWidget():
            self.setGeometry(0, 0, self.parentWidget().width(), self.parentWidget().height())
        self.raise_()
        self.show()

    def ocultar(self):
        self.hide()


# =========================================================
# Tarjeta de aplicación
# =========================================================

class TarjetaApp(QFrame):
    clicked = Signal()

    def __init__(self, icono, nombre_app, desc_corta, desc_larga, parent=None):
        super().__init__(parent)
        self.setObjectName("tarjeta_app")
        self.setProperty("resaltado", False)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setCursor(Qt.PointingHandCursor)
        
        # Ajuste de políticas de tamaño para evitar recorte de texto
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.MinimumExpanding)

        layout_principal = QHBoxLayout(self)
        layout_principal.setContentsMargins(18, 18, 18, 18)
        layout_principal.setSpacing(20)

        # LADO IZQUIERDO
        layout_izq = QVBoxLayout()
        layout_izq.setAlignment(Qt.AlignVCenter | Qt.AlignHCenter)
        layout_izq.setSpacing(8)

        etiqueta_icono = QLabel()
        etiqueta_icono.setFixedSize(76, 76)
        etiqueta_icono.setPixmap(icono)
        etiqueta_icono.setScaledContents(True)
        layout_izq.addWidget(etiqueta_icono, 0, Qt.AlignHCenter)

        etiqueta_nombre = QLabel(nombre_app)
        etiqueta_nombre.setObjectName("nombre_app_tarjeta")
        etiqueta_nombre.setAlignment(Qt.AlignCenter)
        layout_izq.addWidget(etiqueta_nombre, 0, Qt.AlignHCenter)

        contenedor_izq = QWidget()
        contenedor_izq.setLayout(layout_izq)
        contenedor_izq.setFixedWidth(110)
        layout_principal.addWidget(contenedor_izq)

        # LADO DERECHO
        layout_der = QVBoxLayout()
        layout_der.setAlignment(Qt.AlignVCenter)
        layout_der.setSpacing(8)

        etiqueta_desc_corta = QLabel(desc_corta)
        etiqueta_desc_corta.setObjectName("desc_corta_app")
        etiqueta_desc_corta.setWordWrap(True)
        etiqueta_desc_corta.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.MinimumExpanding)
        layout_der.addWidget(etiqueta_desc_corta)

        etiqueta_desc_larga = QLabel(desc_larga)
        etiqueta_desc_larga.setObjectName("desc_larga_app")
        etiqueta_desc_larga.setWordWrap(True)
        etiqueta_desc_larga.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.MinimumExpanding)
        layout_der.addWidget(etiqueta_desc_larga)

        layout_principal.addLayout(layout_der, 1)

    def _refrescar_estilo(self):
        self.style().unpolish(self)
        self.style().polish(self)

    def enterEvent(self, evento):
        self.setProperty("resaltado", True)
        self._refrescar_estilo()
        super().enterEvent(evento)

    def leaveEvent(self, evento):
        self.setProperty("resaltado", False)
        self._refrescar_estilo()
        super().leaveEvent(evento)

    def mousePressEvent(self, evento):
        if evento.button() == Qt.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(evento)


# =========================================================
# Ventana Principal
# =========================================================

class Ventana(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Bienvenido")
        self.resize(840, 800)
        self.setMinimumWidth(740)

        self.tema_oscuro_activo = False
        self.hilo_actual = None

        layout_raiz = QVBoxLayout()
        layout_raiz.setContentsMargins(20, 20, 20, 20)
        layout_raiz.setSpacing(14)

        # Cabecera
        layout_cabecera = QHBoxLayout()
        layout_cabecera.setSpacing(12)

        self.logo = QLabel()
        self.logo.setFixedSize(56, 56)
        self.logo.setScaledContents(True)
        pixmap = QPixmap("mi_logo.png")
        if not pixmap.isNull():
            self.logo.setPixmap(pixmap)
        layout_cabecera.addWidget(self.logo, 0, Qt.AlignTop)

        layout_textos = QVBoxLayout()
        layout_textos.setSpacing(4)

        titulo = QLabel("BIENVENIDO A MUNDOALEXO OS")
        titulo.setObjectName("titulo")
        titulo.setStyleSheet("font-size: 22px; font-weight: 900; letter-spacing: 1px;")
        titulo.setWordWrap(True)
        layout_textos.addWidget(titulo)

        subrayado = QFrame()
        subrayado.setObjectName("subrayado")
        subrayado.setAttribute(Qt.WA_StyledBackground, True)
        subrayado.setFixedHeight(3)
        subrayado.setFixedWidth(180)
        layout_textos.addWidget(subrayado)

        subtitulo = QLabel(
            "Instalador de Aplicaciones. Acá tienes un listado de indispensables "
            "para el diseñador o el gamer para instalar inmediatamente."
        )
        subtitulo.setObjectName("subtitulo")
        subtitulo.setWordWrap(True)
        layout_textos.addWidget(subtitulo)

        layout_cabecera.addLayout(layout_textos, 1)

        self.boton_tema = QPushButton("🌙")
        self.boton_tema.setObjectName("boton_tema")
        self.boton_tema.setFixedSize(34, 34)
        self.boton_tema.setToolTip("Cambiar tema claro/oscuro")
        self.boton_tema.clicked.connect(self.cambiar_tema)
        layout_cabecera.addWidget(self.boton_tema, 0, Qt.AlignTop)

        layout_raiz.addLayout(layout_cabecera)

        aviso = QLabel(
            "⚠️ Al presionar para instalar una aplicación, el sistema te pedirá "
            "la contraseña 2 veces: una para actualizar y otra para instalar."
        )
        aviso.setObjectName("aviso")
        aviso.setWordWrap(True)
        layout_raiz.addWidget(aviso)

        # Contenido de Tarjetas
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        contenedor = QWidget()
        self.layout_principal = QVBoxLayout(contenedor)
        self.layout_principal.setSpacing(6)

        apps_creatividad = [
            (
                "Krita", 
                "Programa de ilustración digital.", 
                "Programa profesional de pintura digital, ilustración y animación 2D. Sirve como alternativa a Photoshop.", 
                "krita.png", "#8e24aa", lambda: self.instalar_apt("krita", "Krita")
            ),
            (
                "Inkscape", 
                "Diseño en vectores.", 
                "Editor de gráficos vectoriales de código abierto y gratuito. Alternativa a programas como Adobe Illustrator.", 
                "inkscape.png", "#455a64", lambda: self.instalar_apt("inkscape", "Inkscape")
            ),
            (
                "Gimp", 
                "Editor de imágenes y retoque fotográfico.", 
                "Alternativas a Photoshop, utilizado para crear diseños gráficos, logotipos, fotomontajes y manipular fotografías.", 
                "gimp.png", "#5c6bc0", lambda: self.instalar_apt("gimp", "GIMP")
            ),
            (
                "Kdenlive", 
                "Editor de videos.", 
                "Permite editar proyectos audiovisuales en una línea de tiempo multipista con pistas ilimitadas de video y audio.", 
                "kdenlive.png", "#1e88e5", lambda: self.instalar_apt("kdenlive", "Kdenlive")
            ),
            (
                "OBS Studio", 
                "Grabar pantalla y Streaming.", 
                "Capturar cámaras web, juegos, imágenes y texto en escenas personalizables para emitir en YouTube o Twitch.", 
                "obs-studio.png", "#333333", lambda: self.instalar_apt("obs-studio", "OBS Studio")
            ),
            (
                "Blender", 
                "Diseño y animación 3D.", 
                "Escultura digital, animación, simulación, renderizado, composición y edición de vídeo. Es utilizada en cine y videojuegos.", 
                "blender.png", "#fb8c00", lambda: self.instalar_apt("blender", "Blender")
            ),
            (
                "Bambu Studio",
                "Impresión y diseño 3D.",
                "Software de corte avanzado y preparación de modelos 3D optimizado para impresoras y gestión de filamentos.",
                "bambu-studio.png", "#009688", lambda: self.instalar_apt("bambu-studio", "Bambu Studio")
            ),
            (
                "Goxel",
                "Creación 3D voxel art.",
                "Editor de arte voxel de código abierto para crear y editar modelos 3D basados en pequeños cubos o vóxeles.",
                "goxel.png", "#e91e63", lambda: self.instalar_apt("goxel", "Goxel")
            ),
            (
                "Affinity",
                "Suite de diseño alternativa a Adobe.",
                "Aplicaciones de nivel profesional para edición fotográfica, diseño vectorial y maquetación de páginas.",
                "affinity.png", "#1565c0", lambda: self.instalar_apt("affinity", "Affinity")
            ),
        ]

        apps_juegos = [
            (
                "Steam", 
                "Plataforma de videojuegos.", 
                "Permite descargar, instalar y gestionar miles de juegos modernos con compatibilidad para Linux gracias a Proton.", 
                "steam.png", "#37474f", lambda: self.instalar_apt("steam-installer", "Steam")
            ),
            (
                "Heroic Games", 
                "Launcher para Epic, GOG y Amazon.", 
                "Inicia sesión en tus cuentas para descargar y ejecutar títulos usando tecnologías compatibles integradas.", 
                "heroic.png", "#7b1fa2", self.instalar_heroic
            ),
            (
                "Faugus Launcher", 
                "Launcher liviano para juegos de Windows.", 
                "Ideal para arrancar instalaciones independientes que no pertenecen a otras tiendas o bibliotecas usando Wine/Proton.", 
                "faugus.png", "#6d4c41", self.instalar_faugus
            ),
            (
                "Luanti", 
                "Juego de estilo voxel (Minetest).", 
                "Motor de videojuegos tipo voxel altamente modificable para explorar y crear con bloques, antes conocido como Minetest.", 
                "luanti.png", "#43a047", lambda: self.instalar_apt("luanti", "Luanti")
            ),
            (
                "Frogatto",
                "Juego de plataformas en 2D.",
                "Aventura clásica de plataformas con un hermoso estilo pixel art protagonizada por una rana y mecánicas de atrapar.",
                "frogatto.png", "#4caf50", lambda: self.instalar_apt("frogatto", "Frogatto")
            ),
            (
                "0 A.D.",
                "Juego de estrategia histórico.",
                "Juego de estrategia en tiempo real (RTS) de código abierto centrado en el desarrollo de civilizaciones y combates antiguos.",
                "0ad.png", "#ffb300", lambda: self.instalar_apt("0ad", "0 A.D.")
            )
        ]

        self.agregar_seccion("CREATIVIDAD", apps_creatividad)
        self.agregar_seccion("JUEGOS", apps_juegos)

        self.layout_principal.addStretch()

        scroll.setWidget(contenedor)
        layout_raiz.addWidget(scroll)

        self.setLayout(layout_raiz)
        self.capa_carga = CapaCarga(self)
        self.aplicar_tema()

    def agregar_seccion(self, titulo, apps, columnas=2):
        etiqueta_categoria = QLabel(titulo)
        etiqueta_categoria.setObjectName("categoria")
        self.layout_principal.addWidget(etiqueta_categoria)

        contenedor_grid = QWidget()
        grid = QGridLayout(contenedor_grid)
        grid.setSpacing(18)
        grid.setContentsMargins(0, 10, 0, 10)

        for indice, (nombre_app, desc_corta, desc_larga, archivo_icono, color_respaldo, callback) in enumerate(apps):
            fila = indice // columnas
            columna = indice % columnas
            icono = cargar_icono(archivo_icono, nombre_app, color_respaldo)
            tarjeta = TarjetaApp(icono, nombre_app, desc_corta, desc_larga)
            tarjeta.clicked.connect(callback)
            grid.addWidget(tarjeta, fila, columna)

        for columna in range(columnas):
            grid.setColumnStretch(columna, 1)

        self.layout_principal.addWidget(contenedor_grid)

    def resizeEvent(self, evento):
        super().resizeEvent(evento)
        if hasattr(self, "capa_carga") and self.capa_carga.isVisible():
            self.capa_carga.setGeometry(0, 0, self.width(), self.height())

    def aplicar_tema(self):
        if self.tema_oscuro_activo:
            self.setStyleSheet(TEMA_OSCURO)
            self.boton_tema.setText("☀️")
        else:
            self.setStyleSheet(TEMA_CLARO)
            self.boton_tema.setText("🌙")

    def cambiar_tema(self):
        self.tema_oscuro_activo = not self.tema_oscuro_activo
        self.aplicar_tema()

    def iniciar_instalacion(self, funcion_trabajo, *args, nombre_app="la aplicación", **kwargs):
        if self.hilo_actual is not None and self.hilo_actual.isRunning():
            return
        self.capa_carga.mostrar(f"Instalando {nombre_app}...\nPor favor espera")
        self.hilo_actual = HiloInstalacion(funcion_trabajo, *args, **kwargs)
        self.hilo_actual.finalizado.connect(
            lambda exito, error: self.instalacion_finalizada(nombre_app, exito, error)
        )
        self.hilo_actual.start()

    def instalacion_finalizada(self, nombre_app, exito, error):
        self.capa_carga.ocultar()
        if not exito:
            print(f"Error instalando {nombre_app}: {error}")

    def instalar_apt(self, paquete, nombre_app=None):
        nombre_app = nombre_app or paquete
        self.iniciar_instalacion(self._trabajo_apt, paquete, nombre_app=nombre_app)

    def _trabajo_apt(self, paquete):
        subprocess.run(["pkexec", "apt", "update"], check=False)
        subprocess.run(["pkexec", "apt", "install", "-y", paquete], check=False)

    def instalar_heroic(self):
        self.iniciar_instalacion(self._trabajo_heroic, nombre_app="Heroic Games Launcher")
    def _trabajo_heroic(self):
        pass

    def instalar_faugus(self):
        self.iniciar_instalacion(self._trabajo_faugus, nombre_app="Faugus Launcher")
    def _trabajo_faugus(self):
        pass

if __name__ == "__main__":
    inicializar_iconos()
    
    app = QApplication([])
    ventana = Ventana()
    ventana.show()
    app.exec()