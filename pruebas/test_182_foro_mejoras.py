"""Ideas del foro para la 1.8.2: la música de tu discoteca frente a la moda de la semana (arreglo), ceder un negocio y
devolverlo a como estaba (issue 74), los guardias que reaccionan cuando coges lo que vigilaban, y la separación y el
divorcio cuando tu pareja descubre que la engañas."""
import pygame

from juego import imperio as I
from juego import menus_juego
from juego.menus import Menu


def _dicho(robot, desde=0):
    return " | ".join(robot.app.voz.registro[desde:])


def _cerrar(robot):
    p = robot.p
    while robot.app.pila[-1] is not p:
        robot.app.pila.pop()


def _textos(menu):
    return [o.texto for o in menu.opciones]


def _partida(robot, **opciones):
    p = robot.nueva_partida()
    for k, v in dict(dict(sucesos=False, patrullas_calle=False, ambulancias=False, charla_peatones="nada"), **opciones).items():
        p.cfg[k] = v
    p.t_evento = 1e9
    p.j.dinero = 300000
    return p


# ------------------------------------------------------------------ la discoteca: tu música y la moda de la semana
def _musica_distinta(moda):
    return next(o["id"] for o in I.opciones_disco("musica") if o["id"] != moda)


def test_la_moda_no_cambia_tu_musica_y_se_dice_claro(robot):
    p = _partida(robot)
    l = p.lugares["club_neon"]
    p.j.propiedades.append(l.id)
    moda = p.disco_moda()
    tuya = _musica_distinta(moda)
    texto = p.disco_poner(l, "musica", tuya)
    assert "así se queda" in texto and I.opcion_disco(moda)["nombre"] in texto and "la música que eliges tú" in texto
    # al cambiar de semana: «tu club sigue con lo tuyo; esta semana se lleva lo otro»
    p.imp()["moda"]["hasta"] = p.dia - 1
    n = len(robot.app.voz.registro)
    nueva = p.disco_moda()
    dicho = _dicho(robot, n)
    assert p.disco(l)["musica"] == tuya                           # la moda nunca toca tu música
    if nueva != tuya:
        assert "Club Neón sigue con " + I.opcion_disco(tuya)["nombre"] in dicho or "Tu club Club Neón sigue con" in dicho
        assert "se lleva " + I.opcion_disco(nueva)["nombre"] in dicho
    else:
        assert "justo lo que se lleva esta semana" in dicho
    # el menú de la discoteca dice las dos cosas por separado
    menus_juego.lugar(p, l)
    cab = next(t for t in _textos(robot.app.pila[-1]) if t.startswith("Discoteca. Fama"))
    assert ("Tu música sigue siendo" in cab) or ("justo lo que se lleva" in cab)
    _cerrar(robot)


def test_coincidir_con_la_moda_se_anuncia(robot):
    p = _partida(robot)
    l = p.lugares["club_neon"]
    p.j.propiedades.append(l.id)
    moda = p.disco_moda()
    texto = p.disco_poner(l, "musica", moda)
    assert "Justo lo que se lleva esta semana" in texto and "por ciento más de gente" in texto
    assert "ya pone" in p.disco_moda_txt(moda)
