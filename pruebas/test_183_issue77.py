"""Issue 77: en tu concesionario, el coche robado que traías conduciendo no se podía meter en la exposición: «no hay
ningún coche robado tuyo aparcado en la puerta». El juego marca `propio` en todo vehículo al que te subes, también al
robado, y el concesionario descartaba los `propio`. Ahora vale el que has robado tú, aparcado cerca de la puerta, y si
no vale se dice por qué."""
from juego import locales as L
from test_180_locales import _empezar


def _concesionario(p):
    p.j.dinero = 200000
    l = p.lug("concesionario")
    L.tomar(p, l, "amenaza", elegir=False)
    L.cambiar_modo(p, l, "propio")
    return l, L.estado(p, l)


def _modelo(p, l):
    return min(L.modelos_de(p, l), key=lambda m: m["precio"])["id"]


def _traido(p, l, dx):
    """Un coche robado de verdad: te subes forzándolo, lo llevas y te bajas a `dx` metros de la puerta."""
    v = p.crear_vehiculo(_modelo(p, l), l.x + dx, l.y, 0, None)
    p.j.x, p.j.y = v.x, v.y
    p._subir(v, True, callar=True)
    assert getattr(v, "propio", False) and getattr(v, "robado", False)
    v.vel = 0.0
    p.salir_vehiculo()
    assert p.j.veh is None
    return v


def test_el_robado_que_traes_conduciendo_entra_en_la_exposicion(robot):
    p = _empezar(robot)
    l, e = _concesionario(p)
    v = _traido(p, l, 12)                                    # a unos doce metros de la puerta, como en el aviso
    p.j.x, p.j.y = l.x, l.y
    assert L.traer_robado(p, l)
    assert e["coches"][-1]["robado"] and v not in p.vehiculos


def test_vale_aunque_ya_no_sea_el_ultimo_del_que_te_bajaste(robot):
    p = _empezar(robot)
    l, e = _concesionario(p)
    v = _traido(p, l, 10)
    p.ultimo_veh = None                                      # te has subido a otro, o el juego ya lo ha olvidado
    assert L.robado_cerca(p, l) is v
    assert L.traer_robado(p, l)


def test_si_no_vale_dice_por_que(robot):
    p = _empezar(robot)
    l, e = _concesionario(p)
    antes = len(e.get("coches", []))
    assert L.robado_cerca(p, l, motivo=True)[0] is None
    v = _traido(p, l, 60)                                    # demasiado lejos
    p.j.x, p.j.y = l.x, l.y
    v2, por_que = L.robado_cerca(p, l, motivo=True)
    assert v2 is None and "60 metros" in por_que and str(int(L.AJC("radio_robado"))) in por_que
    assert not L.traer_robado(p, l) and len(e.get("coches", [])) == antes
    assert "60 metros" in robot.dicho()
    v.x, v.y = l.x + 5, l.y                                  # ya cerca, pero es tuyo, con papeles
    v.mio = True
    assert "con papeles" in L.robado_cerca(p, l, motivo=True)[1]


def test_el_radio_esta_en_los_datos_y_en_el_editor():
    import json
    d = json.load(open("data/datos/vida.json", encoding="utf-8"))
    assert any(isinstance(x, dict) and x.get("radio_robado") == 25 for x in d["concesionario_propio"])
    assert '"radio_robado"' in open("editor/esquema_locales.py", encoding="utf-8").read()
