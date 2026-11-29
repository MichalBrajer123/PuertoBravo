"""Cómo suena el mundo, en los datos: acustica.json se lee como las demás secciones (con los mods encima y protegido en
el juego compilado) y se cambia con el editor de mods."""
import os

from juego import acustica, cifrado, mundo, rutas


def test_las_secciones_se_cargan_con_los_datos():
    d = mundo.cargar_datos(con_mods=False, traducir=False)
    for clave in acustica.SECCIONES:
        assert d[clave], clave
    t = acustica.datos()
    assert t["ecos"]["callejon"] == (0.08, 0.29) and t["suelas"]["bota"] == "suela_bota"
    assert t["grupos"]["combate"][0] == "disparo_" and "intermitente" in t["protegidos"]
    assert t["fuga_locales"]["distancia"] == 24 and t["multitud"]["prob_risa"] == 0.2
    assert acustica.grupo_sonoro("disparo_pistola", "efectos") == "combate" and acustica.protegido("cruce")


def test_un_mod_cambia_un_eco_y_anade_una_senal_protegida():
    d = mundo.cargar_datos(con_mods=False, traducir=False)
    d["ecos_lugares"] = [dict(e, nivel=0.5) if e["id"] == "nave" else e for e in d["ecos_lugares"]]
    d["ajustes_acustica"][0] = dict(d["ajustes_acustica"][0], protegidos=["mi_senal"], gente_risa_pct=0)
    acustica.configurar(d)
    try:
        assert acustica.eco("nave") == (0.125, 0.5) and acustica.protegido("mi_senal")
        assert acustica.datos()["multitud"]["prob_risa"] == 0.0
    finally:
        mundo.cargar_datos(con_mods=False, traducir=False)               # lo deja como estaba


def test_lo_que_falta_vale_lo_de_serie():
    acustica.configurar({})
    try:
        assert acustica.lluvia(True, "acera") == "lluvia_cabina" and acustica.suela("bota") is not None
        assert acustica.datos()["multitud"]["murmullo"] == "murmullo"
    finally:
        mundo.cargar_datos(con_mods=False, traducir=False)


def test_en_el_juego_compilado_se_lee_protegido(tmp_path, monkeypatch):
    # el fallo que había: acustica.json se abría a mano y, protegido como acustica.pbd, no se encontraba
    original = mundo._leer_json(os.path.join(rutas.DATOS, "acustica.json"))
    cifrado.escribir_json(str(tmp_path / ("acustica" + rutas.EXT_DATOS)), original, cifrado=True)
    monkeypatch.setattr(rutas, "DATOS", str(tmp_path))
    acustica._DATOS.clear()
    try:
        assert acustica.eco("callejon") == (0.08, 0.29) and acustica.datos()["fuga_locales"]["musica"] == ["club"]
    finally:
        monkeypatch.undo()
        mundo.cargar_datos(con_mods=False, traducir=False)


def test_esta_en_el_editor_de_mods():
    from editor import esquema
    claves = [s[0] for s in esquema.SECCIONES]
    for clave, tipo in (("ajustes_acustica", "ajuste_acustica"), ("grupos_sonido", "grupo_sonido"), ("ecos_lugares", "eco_lugar"), ("suelas_sonido", "suela_sonido")):
        assert clave in claves and tipo in esquema.ESQUEMAS
    campos = {c["k"] for c in esquema.ESQUEMAS["ajuste_acustica"]["campos"]}
    serie = mundo._leer_json(os.path.join(rutas.DATOS, "acustica.json"))["ajustes_acustica"][0]
    assert set(serie) <= campos                                          # cada dato del archivo tiene su campo
    assert claves.index("ajustes_acustica") == claves.index("calzado") + 1
