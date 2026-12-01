"""Cambiar de protagonista sin perder la partida (1.8.3). Crear otra vida o cambiar a ella nunca escribe la ranura por su
cuenta: se pregunta antes (opción «Preguntar antes de cambiar de protagonista»), con una confirmación clara si se guarda,
y se dice en voz lo que queda sin guardar; al rehacer la partida no suena «guardado» ni se dice «Partida cargada». Los
trucos no marcan la ranura hasta guardar. Y el guardado de un cierre inesperado o de antes de actualizar va aparte
(«Recuperado tras un cierre», recuperado.py), sin pisar la ranura, y el menú principal pregunta si se recupera."""
import os

import pygame

from juego import menus_juego, menus_trucos, menus_vida_prot as MV, recuperado
from juego.menus import Menu


def _partida(robot):
    p = robot.nueva_partida()
    p.cfg["sucesos"] = False
    p.t_evento = 1e9
    return p


def _elegir(robot, empieza):
    m = robot.app.pila[-1]
    assert isinstance(m, Menu), m
    m.i = next(k for k, o in enumerate(m.opciones) if o.texto.startswith(empieza))
    robot.tecla(pygame.K_RETURN)


def _sonidos(robot):
    oidos = []
    mez = robot.app.mez
    viejo = mez.sonar
    mez.sonar = lambda n, *a, **k: (oidos.append(n), viejo(n, *a, **k))[1]
    return oidos


def _guardada(robot, dinero=1234):
    """Una partida guardada en la ranura 1, que luego se sigue jugando sin guardar."""
    p = _partida(robot)
    p.j.dinero = dinero
    assert menus_juego.escribir_ranura(p, "1") and p.ranura == "1"
    p.j.dinero = 99999
    return p


def test_cambiar_sin_guardar_no_toca_la_ranura_ni_suena_guardado(robot):
    p = _guardada(robot)
    p.trucos_usar()                                         # probando trucos: la marca está en memoria, no en la ranura
    ruta = menus_juego._archivo("1")
    antes = os.path.getmtime(ruta)
    o, texto = p.vp_crear("alex", "m")
    assert o and "no guarda tu partida" in texto
    oidos = _sonidos(robot)
    MV.cambiar_a(p, o)
    m = robot.app.pila[-1]
    assert m.titulo.startswith("Cambiar a la vida de Álex") and "no guarda tu partida" in m.titulo and "ranura 1" in m.titulo
    assert [x.texto for x in m.opciones] == ["Cambiar sin guardar", "Guardar en su ranura y cambiar", "No, seguir con esta vida"]
    assert all(x.ayuda for x in m.opciones)
    _elegir(robot, "Cambiar sin guardar")
    q = robot.app.partida
    assert q is not p and q.j.nombre == "Álex" and q.ranura == "1"
    robot.frames(30)
    assert "guardado" not in oidos and "cambio_protagonista" in oidos
    dicho = robot.dicho()
    assert "Partida cargada" not in dicho and "El cambio no ha guardado nada" in dicho and "se pierde si sales sin guardar" in dicho
    d = menus_juego.leer_ranura("1")
    assert os.path.getmtime(ruta) == antes and d["jugador"]["dinero"] == 1234 and "trucos" not in d["resumen"] and not d.get("protagonistas")
    assert menus_juego.leer_ranura("1", anterior=True) is None


def test_guardar_y_cambiar_pide_confirmacion_y_deja_la_copia_anterior(robot):
    p = _guardada(robot)
    o, _ = p.vp_crear("alex", "m")
    MV.cambiar_a(p, o)
    _elegir(robot, "Guardar en su ranura y cambiar")
    conf = robot.app.pila[-1]
    assert conf.titulo.startswith("Esto guarda tu partida en la ranura 1; lo de antes queda como copia anterior y se recupera en Cargar partida. ¿Seguir?")
    _elegir(robot, "No, volver")                            # sin guardar
    assert menus_juego.leer_ranura("1")["jugador"]["dinero"] == 1234 and robot.app.partida is p
    _elegir(robot, "Guardar en su ranura y cambiar")
    oidos = _sonidos(robot)
    _elegir(robot, "Sí, guardar y cambiar")
    q = robot.app.partida
    assert q is not p and q.j.nombre == "Álex" and q.ranura == "1"
    assert "guardado" in oidos and "Antes del cambio, tu partida se ha guardado en la ranura 1" in robot.dicho()
    d = menus_juego.leer_ranura("1")
    assert d["jugador"]["dinero"] == 99999 and d["protagonistas"][0]["id"] == o["id"]
    assert menus_juego.leer_ranura("1", anterior=True)["jugador"]["dinero"] == 1234     # lo de antes, en Cargar partida


def test_sin_preguntar_cambia_al_momento_sin_guardar_y_lo_dice(robot):
    p = _partida(robot)
    p.cfg["preguntar_cambio_protagonista"] = False
    o, _ = p.vp_crear("sam", "h")
    MV.cambiar_a(p, o)
    q = robot.app.partida
    assert q is not p and "aún no está guardada en ninguna ranura" in robot.dicho()
    assert all(menus_juego.leer_ranura(r) is None for r in menus_juego.RANURAS)


def test_cambiar_aqui_mismo_tambien_pregunta_y_el_servidor_no_cambia(robot):
    p = _partida(robot)
    o, _ = p.vp_crear("alex", "m")
    MV.cambiar_a(p, o, aqui=True)
    assert robot.app.pila[-1].titulo.startswith("Cambiar a la vida de")
    _elegir(robot, "No, seguir con esta vida")
    assert robot.app.partida is p and robot.app.pila[-1] is p
    p.en_servidor = True
    try:
        MV.cambiar_a(p, o)
        assert robot.app.partida is p and "servidor" in robot.dicho()
    finally:
        p.en_servidor = False


def test_los_trucos_no_marcan_la_ranura_hasta_guardar_y_lo_explica_f1(robot):
    p = _guardada(robot)
    p.cfg["permitir_trucos"] = True
    p.trucos_usar()
    assert p.trucos_marcada() and "trucos" not in menus_juego.leer_ranura("1")["resumen"]
    menus_juego.escribir_ranura(p, "1")
    assert "con trucos" in menus_juego.leer_ranura("1")["resumen"]
    textos = []
    menus_trucos.seccion_opciones(lambda t, ops, a: ops, lambda k, t, a: textos.append(a))
    assert "cuando la guardas" in textos[0] and "sin la marca" in textos[0]


def test_la_opcion_y_la_del_guardado_aparte_tienen_su_ayuda(robot):
    robot.app.pila.append(robot.app.pila[-1])
    menus_juego.opciones(robot.app)
    _elegir(robot, "Vida, reputación y consecuencias")
    o = next(x for x in robot.app.pila[-1].opciones if x.texto.startswith("Preguntar antes de cambiar de protagonista"))
    assert "nunca guarda" in o.ayuda and "servidor" in o.ayuda
    robot.app.cerrar(robot.app.pila[-1])
    _elegir(robot, "Partidas guardadas")
    o = next(x for x in robot.app.pila[-1].opciones if x.texto.startswith("Tras un cierre inesperado"))
    assert "Recuperado tras un cierre" in o.ayuda


# ====================================================================== el guardado de emergencia, aparte
def test_un_cierre_inesperado_guarda_aparte_y_el_menu_pregunta(robot):
    p = _guardada(robot)
    p.trucos_usar()
    app = robot.app
    app._registrar_error()
    assert "guardado aparte, sin tocar tu ranura" in robot.dicho()
    assert menus_juego.leer_ranura("1")["jugador"]["dinero"] == 1234
    d = recuperado.leer()
    assert d["jugador"]["dinero"] == 99999 and d["recuperado_de"] == "1" and "con trucos" in d["resumen"]
    # al volver al menú principal (como al abrir el juego otra vez), pregunta una vez
    app.partida = None
    app.pila.clear()
    app._recuperado_preguntado = False
    menus_juego.principal(app)
    m = app.pila[-1]
    assert m.titulo.startswith("El juego se cerró con una partida sin guardar") and "ranura 1" in m.titulo
    _elegir(robot, "Ahora no")
    assert recuperado.leer() is not None
    # también en Cargar partida
    menus_juego.menu_cargar(app)
    assert app.pila[-1].opciones[0].texto.startswith("Recuperado tras un cierre inesperado")
    _elegir(robot, "Recuperado")
    _elegir(robot, "Recuperarlo")
    assert "lo que hay ahora en ella queda como copia anterior" in app.pila[-1].titulo
    _elegir(robot, "Sí, recuperar")
    q = app.partida
    assert q is not None and q.j.dinero == 99999 and q.ranura == "1" and recuperado.leer() is None
    assert menus_juego.leer_ranura("1")["jugador"]["dinero"] == 99999 and menus_juego.leer_ranura("1", anterior=True)["jugador"]["dinero"] == 1234


def test_lo_recuperado_se_puede_descartar_y_con_la_opcion_apagada_va_a_la_ranura(robot):
    p = _guardada(robot)
    assert menus_juego.guardar_por_si_acaso(p, "actualizar") == "aparte"
    assert "al actualizar" in recuperado.texto()
    recuperado.menu(robot.app)
    _elegir(robot, "Descartarlo")
    _elegir(robot, "Sí, descartarlo")
    assert recuperado.leer() is None and menus_juego.leer_ranura("1")["jugador"]["dinero"] == 1234
    p.cfg["guardado_emergencia_aparte"] = False
    assert menus_juego.guardar_por_si_acaso(p) is True
    assert recuperado.leer() is None and menus_juego.leer_ranura("1")["jugador"]["dinero"] == 99999


def test_una_partida_antigua_sin_identidad_tambien_dice_su_ultimo_guardado(robot):
    p = _guardada(robot)
    d = menus_juego.leer_ranura("1")
    d.pop("id_partida")
    from juego import cifrado
    cifrado.escribir_json(menus_juego._archivo("1"), d)
    assert "ranura 1" in p.vp_guardado_txt()
