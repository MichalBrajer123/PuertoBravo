"""Más control sobre los varios protagonistas (1.8.3). Otra vida se hace también a tu gusto, con el mismo creador del
personaje del principio; a una vida hecha a tu gusto se le cambian después el nombre, el apellido, cómo se pronuncia y la
voz; y una vida que no es la primera se quita de la partida, con una confirmación clara de lo que se pierde (su dinero,
su historia y sus vehículos; sus casas vuelven a estar en venta), sin guardar salvo que el jugador lo elija y dejando el
hueco libre. La primera nunca se quita, la que llevas pide cambiar antes, y en un servidor no hay nada de esto."""
import json

import pygame

from juego import genero, menus_juego, menus_vida, menus_vida_prot as MV, rutas, vida_protagonista as V
from juego.menus import EntradaTexto, Menu


def _partida(robot):
    p = robot.nueva_partida()
    for k, v in dict(sucesos=False, patrullas_calle=False, ambulancias=False, charla_peatones="nada").items():
        p.cfg[k] = v
    p.t_evento = 1e9
    return p


def _opcion(robot, texto):
    m = robot.app.pila[-1]
    assert isinstance(m, Menu), robot.dicho()
    for k, o in enumerate(m.opciones):
        if o.texto.startswith(texto):
            m.i = k
            return o
    raise AssertionError(f"no hay opción «{texto}» en {[o.texto for o in m.opciones]}")


def _elegir(robot, texto):
    _opcion(robot, texto)
    robot.tecla(pygame.K_RETURN)


def _escribir(robot, texto):
    assert isinstance(robot.app.pila[-1], EntradaTexto), robot.dicho()
    for _ in range(30):                                     # lo que ya hubiera escrito, fuera
        robot.tecla(pygame.K_BACKSPACE)
    for c in texto:
        robot.tecla(pygame.K_a, unicode=c)
    robot.tecla(pygame.K_RETURN)


def _textos(robot):
    return [o.texto for o in robot.app.pila[-1].opciones]


def _cerrar_menus(robot):
    while robot.app.pila[-1] is not robot.app.partida:
        robot.app.cerrar(robot.app.pila[-1])


def _guardada(robot):
    p = _partida(robot)
    assert menus_juego.escribir_ranura(p, "1") and p.ranura == "1"
    return p


# ====================================================================== otra vida, a tu gusto
def test_otra_vida_a_tu_gusto_con_el_creador_del_principio(robot):
    p = _partida(robot)
    MV.menu_protagonistas(p)
    _elegir(robot, "Empezar otra vida")
    assert robot.app.pila[-1].titulo == "¿Quién más vive en la ciudad?"
    textos = _textos(robot)
    assert textos[0] == "Un protagonista a tu gusto" and any(t.startswith("Álex") for t in textos)
    assert all(o.ayuda for o in robot.app.pila[-1].opciones)
    _elegir(robot, "Un protagonista a tu gusto")
    m = robot.app.pila[-1]
    assert m.titulo == "Crea otro protagonista"
    assert not any(t.startswith("Empezar la partida") for t in _textos(robot)) and any(t.startswith("Empezar esta vida") for t in _textos(robot))
    _elegir(robot, "Empezar esta vida")                     # sin nombre no se crea
    assert not p.vp_otros and "Falta el nombre" in robot.dicho()
    _elegir(robot, "Nombre")
    _escribir(robot, "lía")
    _elegir(robot, "Apellido")
    _escribir(robot, "del Mar")
    _opcion(robot, "Te hablan")
    robot.tecla(pygame.K_RIGHT)
    _opcion(robot, "Conducción")
    for _ in range(3):
        robot.tecla(pygame.K_RIGHT)
    _opcion(robot, "Ventaja de salida")
    robot.tecla(pygame.K_RIGHT)                             # Ahorros: ochocientos euros
    _elegir(robot, "Empezar esta vida")                     # quedan niveles: avisa una vez
    assert not p.vp_otros and "Te quedan 5 niveles" in robot.dicho()
    _elegir(robot, "Empezar esta vida")
    assert robot.app.partida is p and len(p.vp_otros) == 1
    o = p.vp_otros[0]
    jd = o["jugador"]
    assert (jd["personaje"], jd["nombre"], jd["apellido"], jd["genero"]) == ("propio", "Lía", "Del Mar", "m")
    assert jd["dinero"] == 800 and jd["hab"]["conduccion"] == 60.0 * 9 and jd["propiedades"]
    assert p.j.nombre == "Dani" and p.j.genero == "h" and genero.actual == "h"          # tú sigues siendo quien eras
    assert "ya vive en la ciudad" in robot.dicho() and robot.app.pila[-1].titulo == "Protagonistas"
    assert any(t.startswith("Lía Del Mar, en") for t in _textos(robot))
    # y se juega como cualquier otra vida
    ok, _ = p.vp_cambiar_a(o)
    q = robot.app.partida
    assert ok and (q.j.nombre, q.j.genero, q.j.personaje) == ("Lía", "m", "propio") and genero.actual == "m"
    q.vp_cambiar_a(q.vp_otros[0])
    assert genero.actual == "h"


def test_sin_personajes_libres_queda_el_creador(robot, monkeypatch):
    p = _partida(robot)
    usados = [pj["id"] for pj in p.personajes()]
    p.j.personaje = usados[0]
    monkeypatch.setitem(V.AJ.n, "max_protagonistas", 99)
    for ident in usados[1:]:
        p.vp_crear(ident, "h")
    MV.menu_protagonistas(p)
    _elegir(robot, "Empezar otra vida")
    assert _textos(robot) [0] == "Un protagonista a tu gusto" and not any(t.startswith(tuple(pj["nombre"] for pj in p.personajes())) for t in _textos(robot)[1:-1])


# ====================================================================== cambiar el nombre y la voz
def test_a_una_vida_propia_se_le_cambian_el_nombre_y_la_voz(robot):
    p = _partida(robot)
    pj = menus_vida.personaje_propio("Lía", "Del Mar", "m", {"pesca": 2}, "ninguna", "alex")
    o, _ = p.vp_crear(pj)
    lista, _ = p.vp_crear("sam", "h")
    MV.menu_protagonistas(p)
    _elegir(robot, "Sam")                                   # uno de la lista: su nombre es el suyo
    assert not any(t.startswith("Cambiar su nombre") for t in _textos(robot))
    robot.app.cerrar(robot.app.pila[-1])
    _elegir(robot, "Lía")
    o_ = _opcion(robot, "Cambiar su nombre y su voz")
    assert o_.ayuda
    robot.tecla(pygame.K_RETURN)
    m = robot.app.pila[-1]
    assert m.titulo == "Cambiar el nombre y la voz de Lía Del Mar"
    textos = _textos(robot)
    assert textos[0] == "Nombre: Lía" and not any(t.startswith(("Conducción", "Ventaja", "Empezar")) for t in textos)
    assert _opcion(robot, "Te hablan").ajuste is None          # el trato no cambia en una vida empezada
    _elegir(robot, "Nombre")
    _escribir(robot, "Noa")
    _opcion(robot, "Tu voz en las escenas")
    robot.tecla(pygame.K_RIGHT)
    _elegir(robot, "Guardar los cambios")
    jd = o["jugador"]
    assert (jd["nombre"], jd["apellido"], jd["genero"], jd["voz"]) == ("Noa", "Del Mar", "m", "sam")
    assert jd["hab"]["pesca"] == 60.0 * 4 and p.j.nombre == "Dani"
    assert "Noa Del Mar" in robot.dicho() and "No guarda tu partida" in robot.dicho()
    assert robot.app.pila[-1].titulo.startswith("Noa Del Mar")              # la ficha, ya con su nombre
    # Volver sin cambiar nada no toca nada
    _elegir(robot, "Cambiar su nombre y su voz")
    _elegir(robot, "Nombre")
    _escribir(robot, "Otra")
    _elegir(robot, "Volver sin cambiar nada")
    assert jd["nombre"] == "Noa"
    # la vida que llevas, si es propia, también
    assert p.vp_editar(None, {"nombre": "Dani"})[0] is False             # Dani Roca es de la lista
    p.j.personaje = "propio"
    ok, texto = p.vp_editar(None, {"nombre": "Teo", "apellido": "", "voz": "cris"})
    assert ok and (p.j.nombre, p.j.apellido, p.j.voz) == ("Teo", "", "cris")
    assert p.vp_editar(o, {"nombre": "123"})[0] is False                  # sin nombre de verdad, nada


# ====================================================================== quitar una vida
def test_quitar_una_vida_dice_lo_que_se_pierde_y_no_guarda(robot):
    p = _guardada(robot)
    o, _ = p.vp_crear("alex", "m")
    assert menus_juego.escribir_ranura(p, "1")
    jd = o["jugador"]
    jd["dinero"], jd["banco"] = 640, 2000
    casa = p.lugares[jd["propiedades"][0]]
    o["mis_vehiculos"] = [{"modelo": "turismo", "nombre": "Turismo", "x": 0, "y": 0, "mapa": p.mundo.id}]
    o["historia"]["completadas"] = ["tut01"]
    MV.menu_protagonistas(p)
    _elegir(robot, "Álex")
    _elegir(robot, "Quitar esta vida de la partida")
    conf = robot.app.pila[-1]
    assert conf.titulo.startswith("¿Quitar a Álex")
    intro = robot.dicho()
    for trozo in ("para siempre", "640 euros encima y 2000 en el banco", casa.nombre, "vuelven a estar en venta", "1 entre la calle y sus garajes",
                  "1 misiones hechas", "No se puede deshacer, salvo cargando una partida guardada", "hueco libre", "ranura 1"):
        assert trozo in intro, trozo
    textos = _textos(robot)
    assert textos[:3] == ["No, que siga en la partida", "Escuchar otra vez lo que se pierde", "Sí, quitar a Álex Montes sin guardar"]
    assert textos[3].startswith("Sí, quitar a Álex Montes y guardar la partida en la ranura 1")
    assert all(x.ayuda for x in conf.opciones[:4])
    _elegir(robot, "Escuchar otra vez")
    assert "vuelven a estar en venta" in robot.dicho() and robot.app.pila[-1] is conf
    _elegir(robot, "No, que siga")
    assert p.vp_otros == [o]
    _elegir(robot, "Quitar esta vida de la partida")
    _elegir(robot, "Sí, quitar a Álex Montes sin guardar")
    assert p.vp_otros == [] and p.j.stats["vidas_quitadas"] == 1
    assert "Álex" in robot.dicho() and "No se ha guardado nada" in robot.dicho()
    assert robot.app.pila[-1].titulo == "Protagonistas" and not any(t.startswith("Álex") for t in _textos(robot))
    assert menus_juego.leer_ranura("1")["protagonistas"][0]["id"] == o["id"]      # la ranura sigue como estaba
    # su casa vuelve a estar en venta, y queda el hueco para otra vida
    assert p.vp_dueno_casa(casa) == ""
    _cerrar_menus(robot)
    menus_juego.lugar(p, casa)
    assert any(t.startswith("Comprar por") for t in _textos(robot))
    _cerrar_menus(robot)
    assert p.vp_crear_motivo() == "" and p.vp_crear("sam", "h")[0]["id"] == "p2"


def test_quitar_y_guardar_deja_la_copia_anterior(robot):
    p = _guardada(robot)
    o, _ = p.vp_crear("alex", "m")
    assert menus_juego.escribir_ranura(p, "1")
    oidos = []
    viejo = robot.app.mez.sonar
    robot.app.mez.sonar = lambda n, *a, **k: (oidos.append(n), viejo(n, *a, **k))[1]
    MV.quitar_vida(p, o)
    _elegir(robot, "Sí, quitar a Álex Montes y guardar")
    assert p.vp_otros == [] and "guardado ya sin esa vida en la ranura 1" in robot.dicho()
    assert "guardado" in oidos and "cambio_protagonista" in oidos
    assert not menus_juego.leer_ranura("1").get("protagonistas")
    assert menus_juego.leer_ranura("1", anterior=True)["protagonistas"][0]["id"] == o["id"]


def test_sin_preguntar_solo_se_quita_sin_guardar(robot):
    p = _partida(robot)
    p.cfg["preguntar_cambio_protagonista"] = False
    o, _ = p.vp_crear("alex", "m")
    MV.quitar_vida(p, o)
    textos = _textos(robot)
    assert textos[0] == "No, que siga en la partida" and textos[2].startswith("Sí, quitar a Álex Montes sin guardar")
    assert not any("guardar la partida" in t for t in textos)


def test_la_primera_nunca_y_la_que_llevas_pide_cambiar_antes(robot):
    p = _partida(robot)
    o, _ = p.vp_crear("alex", "m")
    MV.menu_protagonistas(p)
    _elegir(robot, "Ahora eres Dani")
    _elegir(robot, "Quitar esta vida")
    assert "primer protagonista" in robot.dicho() and len(p.vp_otros) == 1
    _cerrar_menus(robot)
    p.vp_cambiar_a(o)
    q = robot.app.partida
    primero = q.vp_otros[0]
    assert primero["id"] == "p1"
    assert not q.vp_quitar(primero)[0] and "no se puede quitar nunca" in q.vp_quitar_motivo(primero)
    MV.menu_protagonistas(q)
    _elegir(robot, "Dani")
    assert any(t.startswith("Es tu primer protagonista") for t in _textos(robot)) and not any(t.startswith("Quitar") for t in _textos(robot))
    robot.app.cerrar(robot.app.pila[-1])
    _elegir(robot, "Ahora eres Álex")
    _elegir(robot, "Quitar esta vida")
    assert "Cambia antes a otro" in robot.dicho() and len(q.vp_otros) == 1


def test_en_un_servidor_no_hay_nada_de_esto(robot):
    p = _partida(robot)
    o, _ = p.vp_crear("alex", "m")
    p.en_servidor = True
    try:
        ok, texto = p.vp_quitar(o)
        assert not ok and "servidor" in texto and p.vp_otros == [o]
        assert not p.vp_editar(None, {"nombre": "Teo"})[0]
        MV.menu_protagonistas(p)
        assert "servidor" in robot.dicho()
    finally:
        p.en_servidor = False


def test_una_partida_antigua_carga_y_se_quita_bien(robot):
    p = _partida(robot)
    d = p.a_dict()
    d["protagonistas"] = [{"id": "p2", "jugador": {"nombre": "Vieja", "dinero": 5, "propiedades": ["piso_playa"]}}]   # sin historia ni desde
    robot.app.empezar_partida(d)
    q = robot.app.partida
    o = q.vp_otros[0]
    assert "Vieja" in q.vp_perdidas_txt(o) and q.vp_perdidas(o)["vehiculos"] == 0 and not q.vp_es_propio(o)
    assert q.vp_quitar(o)[0] and q.vp_otros == []


def test_las_frases_estan_en_los_datos_y_en_el_editor(app):
    from editor import esquema
    with open(rutas.data("datos", "vida_protagonista.json"), encoding="utf-8") as f:
        aj = json.load(f)["vida_protagonista"][0]
    campos = {cp["k"] for cp in esquema.ESQUEMAS["ajuste_vida_prot"]["campos"]}
    for k in ("frases_quitar_prot", "frases_retoque_prot"):
        assert aj[k] and k in campos and all("{n}" in x for x in aj[k])


def test_las_opciones_dicen_lo_nuevo(robot):
    robot.app.pila.append(robot.app.pila[-1])
    menus_juego.opciones(robot.app)
    _elegir(robot, "Vida, reputación y consecuencias")
    o = _opcion(robot, "Varios protagonistas")
    assert "a tu gusto" in o.ayuda and "quitar" in o.ayuda
    o = _opcion(robot, "Preguntar antes de cambiar de protagonista")
    assert "Al quitar una vida" in o.ayuda
