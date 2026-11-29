"""Lo que propusieron en el foro tras la 1.8.0: con Me atraen, en Vida social solo sale quien te atrae; y tu pareja pasa
a buscarte en su coche cuando habéis quedado."""
import pygame

from juego import encuentros, recogida


def _partida(robot):
    p = robot.nueva_partida()
    p.cfg["sucesos"] = False
    p.cfg["adultos"] = True
    return p


def _de_genero(p, g):
    return next(x for x in p.dato_adulto("personas") if x.get("genero") == g)


def test_con_me_atraen_solo_sale_quien_te_atrae_aunque_ya_os_conocierais(robot):
    from juego import menus_adultos
    p = _partida(robot)
    hombre, mujer = _de_genero(p, "h"), _de_genero(p, "m")
    p.relacion(hombre["id"])["afinidad"] = 60                     # os conocíais de antes de cambiar la opción
    p.relacion(mujer["id"])["afinidad"] = 60
    p.cfg["atraccion"] = "mujeres"
    assert encuentros.sale_en_vida_social(p, hombre["id"])        # de serie sale todo el mundo: quien no te atrae, como amistad
    p.cfg["social_solo_atrae"] = True
    assert not encuentros.sale_en_vida_social(p, hombre["id"]) and encuentros.sale_en_vida_social(p, mujer["id"])
    menus_adultos.vida_social(p)
    textos = " ".join(o.texto for o in robot.app.pila[-1].opciones)
    assert mujer["nombre"] in textos and hombre["nombre"] not in textos
    robot.app.cerrar(robot.app.pila[-1])
    p.j.pareja = hombre["id"]                                     # tu pareja sale siempre
    assert encuentros.sale_en_vida_social(p, hombre["id"])
    p.j.pareja = ""
    p.cfg["atraccion"] = "todos"
    assert encuentros.sale_en_vida_social(p, hombre["id"])


def test_quien_no_te_atrae_no_te_invita(robot):
    import random
    p = _partida(robot)
    hombre = _de_genero(p, "h")
    r = p.relacion(hombre["id"])
    r.update(afinidad=80, ultimo=p.dia - 2)
    p.cfg["atraccion"] = "mujeres"
    p.cfg["social_solo_atrae"] = True
    for pid in list(p.j.relaciones):
        if pid != hombre["id"]:
            p.j.relaciones.pop(pid)
    assert encuentros.invitacion_diaria(p, random.Random(1)) is None


def test_tu_pareja_pasa_a_buscarte_te_lleva_y_aparca(robot):
    p = _partida(robot)
    pers = _de_genero(p, "m")
    p.relacion(pers["id"])["afinidad"] = 70
    p.j.pareja = pers["id"]
    sitio = next(l for l in p.mundo.lugares.values() if l.tipo in ("bar", "comida") and l.mapa == p.mundo.id)
    encuentros.quedar(p, pers["id"], pers["nombre"], sitio, encuentros.ahora(p) + 120)
    assert "puede pasar a buscarte en su coche" in robot.dicho()
    encuentros.menu_quedadas(p)
    m = robot.app.pila[-1]
    m.i = next(k for k, o in enumerate(m.opciones) if "pasa a buscarte en su coche" in o.texto)
    robot.tecla(pygame.K_RETURN)
    q = encuentros.quedadas(p)[0]
    assert q["recoger"] and "Paso a buscarte" in robot.dicho() or "voy a por ti" in robot.dicho()
    robot.app.cerrar(m)
    q["min"] = encuentros.ahora(p) + 10                           # ya es la hora de salir
    p._t_quedadas = 0
    robot.frames(2)
    c = recogida.es_suyo(p)
    assert c is not None and c["pareja"] == pers["id"] and "buscarte en mi coche" in robot.dicho() or "Voy para allá" in robot.dicho()
    c["t"] = 0                                                    # sale ya
    robot.frames(2)
    v = c["veh"]
    assert v is not None and v.tag == "pareja" and pers["nombre"] in v.nombre
    c["t_limite"] = p.t                                           # llega ya, junto a ti
    robot.frames(2)
    assert c["estado"] == "aqui"
    v.cerrado = False
    p._subir(v, False, callar=True)
    assert c["estado"] == "contigo" and p.gps is not None and p.gps["nombre"] == sitio.nombre
    v.x, v.y = sitio.x, sitio.y                                   # ya estáis allí
    p.j.x, p.j.y = sitio.x, sitio.y
    q["min"] = encuentros.ahora(p)
    p._t_quedadas = 0
    robot.frames(2)
    assert recogida.es_suyo(p) is None and p.j.veh is None and "bajáis" in robot.dicho()


def test_si_no_puede_os_veis_alli_y_si_anulas_se_da_la_vuelta(robot):
    p = _partida(robot)
    pers = _de_genero(p, "m")
    p.relacion(pers["id"])["afinidad"] = 70
    sitio = next(l for l in p.mundo.lugares.values() if l.tipo in ("bar", "comida"))
    encuentros.quedar(p, pers["id"], pers["nombre"], sitio, encuentros.ahora(p) + 10)
    q = encuentros.quedadas(p)[0]
    q["recoger"] = True
    p.j.estrellas = 3                                             # con la policía detrás, no viene
    p._t_quedadas = 0
    robot.frames(2)
    assert recogida.es_suyo(p) is None and "Nos vemos allí" in robot.dicho()
    p.j.estrellas = 0
    q.pop("recogida_hecha")
    p._t_quedadas = 0
    robot.frames(2)
    assert recogida.es_suyo(p) is not None
    encuentros.quedadas(p).clear()                                # anulas la quedada
    p._t_quedadas = 0
    robot.frames(2)
    assert recogida.es_suyo(p) is None


def test_en_los_datos_y_en_el_editor():
    import json
    import os
    from editor import esquema
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    c = json.load(open(os.path.join(raiz, "data", "datos", "vida.json"), encoding="utf-8"))["recogida_pareja"][0]
    assert {"afinidad", "minutos_antes", "modelos", "frases_sale"} <= set(c)
    assert "ajuste_recogida_pareja" in esquema.ESQUEMAS and any(s[0] == "recogida_pareja" for s in esquema.SECCIONES)
    assert set(c) - {"id"} <= {x["k"] for x in esquema.ESQUEMAS["ajuste_recogida_pareja"]["campos"]}
