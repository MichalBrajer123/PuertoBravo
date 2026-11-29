"""Lo que se contó en el foro tras la 1.8.0."""
import binascii
import hashlib


def test_una_cuenta_que_se_quedo_como_jugador_7_toma_el_nombre_elegido(tmp_path):
    from juego import ed25519
    from servidor import nucleo
    from test_servidor import Banco, Cli
    assert nucleo.nombre_de_serie("Jugador 7") and nucleo.nombre_de_serie("jugador") and nucleo.nombre_de_serie("Player 12")
    assert not nucleo.nombre_de_serie("Emilio") and not nucleo.nombre_de_serie("Jugador Pro")
    b = Banco(tmp_path / "s")
    try:
        semilla = hashlib.sha256(b"cuenta antigua").digest()
        pub = binascii.hexlify(ed25519.publica(semilla)).decode()
        b.hacer(lambda: (b.srv.alm.crear_cuenta(pub, "Jugador 7"), b.srv.alm.guardar()))      # como la dejaba un juego anterior a la 1.7.3
        uno = Cli(b, "Emilio", semilla=semilla)
        assert uno.ok
        assert b.hacer(lambda: b.srv.alm.cuenta_por_pub(pub))["nombre"] == "Emilio"
        otra = Cli(b, "Rosa")                                         # un nombre elegido no se cambia por otro
        assert otra.ok
        semilla2 = hashlib.sha256(b"otra antigua").digest()
        pub2 = binascii.hexlify(ed25519.publica(semilla2)).decode()
        b.hacer(lambda: (b.srv.alm.crear_cuenta(pub2, "Jugador 8"), b.srv.alm.guardar()))
        tres = Cli(b, "Rosa", semilla=semilla2)                       # si el nombre ya es de otro, se queda como estaba
        assert tres.ok and b.hacer(lambda: b.srv.alm.cuenta_por_pub(pub2))["nombre"] == "Jugador 8"
    finally:
        b.parar()


def test_sin_preservativos_la_noche_no_se_gasta_y_se_dice_por_que(robot, monkeypatch):
    from juego import escenas_privadas
    p = robot.nueva_partida()
    p.cfg["adultos"] = True
    p.cfg["escenas_directas"] = True
    p.j.intimos = {}
    monkeypatch.setattr(escenas_privadas, "acuerdos", lambda _p: [("{n} quiere que uséis protección.", True)])
    pid = p.dato_adulto("personas")[0]["id"]
    r = p.relacion(pid)
    p._hecho_hoy(r, "noche")
    nombre = p.persona_social(pid)["nombre"]
    if not escenas_privadas.ofrecer(p, nombre, "romantico", "En casa", lambda *a: None, pid=pid):
        raise AssertionError("sin escena privada para una noche romántica")
    m = robot.app.pila[-1]
    m.i = next(k for k, o in enumerate(m.opciones) if o.texto == "Decir que sí")
    m.opciones[m.i].accion()
    assert "no llevas preservativos" in robot.dicho() and "tienda discreta del club" in robot.dicho()
    assert r.get("hoy", {}).get("noche") != p.dia                      # la noche de hoy sigue libre
