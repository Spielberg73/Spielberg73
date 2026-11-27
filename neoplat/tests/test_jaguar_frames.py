"""Que la Jaguar dibuje **todos** los fotogramas, tambien andando.

Esta prueba existe porque el fallo que busca no se ve en ninguna captura
suelta: sale bien una de cada dieciseis. Hay que contar.

El Object Processor de la Jaguar **gasta** la lista de objetos segun la
dibuja: va restando de la altura de cada objeto y sumando a su direccion,
asi que cuando termina la pantalla la lista ya no sirve para la siguiente.
El juego la vuelve a volcar cada frame. Y ahi esta la trampa: si un frame
tarda mas de un retrazo -porque toca uno caro- el retrazo pasa **mientras el
juego todavia esta pensando**, el chip recorre una lista ya gastada y no
dibuja nada. Ese fotograma sale entero del color de fondo.

Se encontro conduciendo, donde pasaba uno de cada dos y se veia a la legua, y
se arreglo con una interrupcion de retrazo y una lista maestra aparte. Pero el
arreglo se dejo encendido **solo** para la vista de carretera, y el peligro no
es la carretera: es tardar mas de un retrazo, que le pasa a cualquier juego en
cuanto se pone cuesta arriba. CIELO ROJO, con sus cuatro capas de parallax,
perdia el 6,3% de los fotogramas mientras la camara se movia. Se veia como un
parpadeo, y lo dijo quien miraba el video, no una prueba.

Asi que lo que se mide aqui es lo tonto y lo que importa: **cuantos fotogramas
salen de un solo color**. En los tres sitios donde el riesgo es distinto:

  * en la pantalla de titulo, que es fija y nunca fallo;
  * parado dentro del nivel, que es el caso barato;
  * y **andando**, que es cuando el frame se encarece y es el unico de los tres
    que llegaba a fallar.

Un fotograma de un solo color no es necesariamente un fallo -un fundido
legitimo lo es-, por eso el tope no es cero del todo sino el 1%: lo que se
persigue es el goteo, no un frame suelto.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from comun import KIT

sys.path.insert(0, os.path.join(KIT, "tools"))

EJEMPLO = os.path.join(KIT, "examples", "cielo-rojo")

ARRANQUE = 200       # frames hasta que la pantalla de titulo esta puesta
ENTRAR = 150         # y los que tarda en entrar al nivel
MIRAR = 300          # cuantos se cuentan en cada sitio
TOPE = 1.0           # % de fotogramas de un solo color que se tolera
UNICOLOR = 0.97      # a partir de que proporcion se llama "de un solo color"


def _de_un_solo_color(frame):
    """Si casi todo el fotograma es el mismo color, no hay nada dibujado.

    Se mira una muestra -uno de cada diecisiete pixeles- porque contar medio
    millon de tuplas por frame en Python cuesta mas que emularlo.
    """
    _ancho, _alto, pixeles = frame
    muestra = pixeles[::17]
    if not muestra:
        return False
    cuenta = {}
    for p in muestra:
        cuenta[p] = cuenta.get(p, 0) + 1
    return max(cuenta.values()) > len(muestra) * UNICOLOR


class TestNoSeQuedaEnNegro(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(KIT, "tests"))
        from libretro import buscar_core
        import emulador_jaguar

        if not buscar_core(emulador_jaguar.CORE, "NEOPLAT_CORE_JAGUAR"):
            raise unittest.SkipTest("no esta instalado el core de Virtual Jaguar")
        if not shutil.which("m68k-linux-gnu-gcc") and \
           not shutil.which("m68k-elf-gcc"):
            raise unittest.SkipTest("no hay un compilador de 68000 instalado")

        cls.tmp = tempfile.mkdtemp(prefix="neoplat-jagframes-")
        hecho = subprocess.run(
            [sys.executable, os.path.join(KIT, "ngplat"), "compilar", EJEMPLO,
             "--sistema", "jaguar", "--salida", cls.tmp, "--make"],
            capture_output=True, text=True, timeout=1800)
        if hecho.returncode != 0:
            raise unittest.SkipTest("no se ha podido construir el cartucho:\n%s"
                                    % hecho.stderr[-800:])
        roms = [n for n in os.listdir(os.path.join(cls.tmp, "rom"))
                if n.endswith(".j64")]
        if not roms:
            raise unittest.SkipTest("el Makefile no ha dejado ningun .j64")
        cls.rom = os.path.join(cls.tmp, "rom", roms[0])
        cls.medidas = None

    @classmethod
    def tearDownClass(cls):
        if getattr(cls, "tmp", ""):
            shutil.rmtree(cls.tmp, ignore_errors=True)

    def _medir(self):
        """Los tres sitios de una tirada: arrancar el emulador cuesta lo suyo."""
        if TestNoSeQuedaEnNegro.medidas is not None:
            return TestNoSeQuedaEnNegro.medidas
        import emulador_jaguar
        from libretro import Emulador, buscar_core

        emu = Emulador(buscar_core(emulador_jaguar.CORE, "NEOPLAT_CORE_JAGUAR"),
                       sistema=tempfile.mkdtemp(prefix="neoplat-jag-"))
        emu.cargar(self.rom)

        def contar():
            vacios = vistos = 0
            for _ in range(MIRAR):
                emu.avanzar(1)
                if not emu.frame:
                    continue
                vistos += 1
                if _de_un_solo_color(emu.frame):
                    vacios += 1
            return (100.0 * vacios / vistos) if vistos else None, vistos

        emu.avanzar(ARRANQUE)
        medidas = {"titulo": contar()}
        emu.pulsar(emulador_jaguar.EMPEZAR)
        emu.avanzar(4)
        emu.pulsar()
        emu.avanzar(ENTRAR)
        medidas["parado"] = contar()
        emu.pulsar("RIGHT")
        medidas["andando"] = contar()
        TestNoSeQuedaEnNegro.medidas = medidas
        return medidas

    def test_andando_no_se_pierde_ningun_fotograma(self):
        """El que de verdad importa: es el unico que llegaba a fallar.

        Con el arreglo apagado da 6,3; con el puesto, 0.
        """
        medidas = self._medir()
        porcentaje, vistos = medidas["andando"]
        self.assertIsNotNone(porcentaje, "el emulador no ha dibujado nada")
        self.assertGreater(vistos, MIRAR // 2,
                           "solo %d fotogramas de %d: el emulador no esta "
                           "corriendo bien" % (vistos, MIRAR))
        self.assertLessEqual(
            porcentaje, TOPE,
            "andando se pierde el %.1f%% de los fotogramas: la lista de "
            "objetos se esta volcando tarde y el chip recorre una gastada. "
            "Medido: %s" % (porcentaje, _bonito(medidas)))

    def test_ni_parado_ni_en_el_titulo(self):
        """Estos dos nunca fallaron, y por eso estan: si algun dia fallan, el
        fallo es otro y conviene saber que no es el de la lista gastada."""
        medidas = self._medir()
        for donde in ("titulo", "parado"):
            with self.subTest(donde=donde):
                porcentaje, _vistos = medidas[donde]
                self.assertIsNotNone(porcentaje)
                self.assertLessEqual(
                    porcentaje, TOPE,
                    "en '%s' se pierde el %.1f%% de los fotogramas: %s"
                    % (donde, porcentaje, _bonito(medidas)))


def _bonito(medidas):
    return ", ".join("%s=%.1f%%" % (k, v[0] if v[0] is not None else -1)
                     for k, v in sorted(medidas.items()))


if __name__ == "__main__":
    unittest.main()
