"""Esquema del editor para el agua limpia (issue 67, versión 1.8.1; data/datos/limpieza.json, juego/limpieza.py): los
números y las frases, las zonas de agua con sus sitios y la basura que se recoge en las rondas; y lo que se añade a los
peces (los kilos de la basura que se pesca)."""
from juego.i18n import tr
from juego import limpieza


def c(k, e, t="texto", ayuda="", **kw):
    d = {"k": k, "e": e, "t": t, "ayuda": ayuda}
    d.update(kw)
    return d


_G_AGUA = tr("Zonas de agua y pesca")
_G_BOLSA = tr("Bolsa y contenedor")
_G_RONDA = tr("Rondas de limpieza")
_G_PAGA = tr("Paga y prestigio")
_G_VERT = tr("Gente que tira basura")
_G_BALN = tr("Balneario y radio")

# clave: (etiqueta, grupo, ayuda, mínimo, máximo)
_NUMEROS = {
    "inicial": (tr("Lo limpia que está una zona al empezar, de 0 a 100"), _G_AGUA, tr("La de una zona que no dice la suya, como las que se hacen solas en cada localidad."), 0, 100),
    "minimo": (tr("Lo más sucia que se queda una zona si nadie la limpia"), _G_AGUA, "", 0, 100),
    "ensucia_dia": (tr("Lo que se ensucia cada día una zona"), _G_AGUA, tr("Con cero, el agua no empeora sola."), 0, 100),
    "sube_kilo": (tr("Lo que se limpia la zona por cada kilo de basura que sale"), _G_AGUA, "", 0.01, 100),
    "sube_max_pieza": (tr("Lo que limpia como mucho una sola pieza"), _G_AGUA, tr("Para que una moto hundida no deje la bahía limpia de golpe."), 0.1, 100),
    "basura_sucia": (tr("Basura al pescar con el agua muy sucia, veces la de serie"), _G_AGUA, "", 0.01, 20),
    "basura_limpia": (tr("Basura al pescar con el agua muy limpia, veces la de serie"), _G_AGUA, "", 0.01, 20),
    "buenos_sucia": (tr("Peces buenos con el agua muy sucia, veces lo de serie"), _G_AGUA, "", 0.01, 20),
    "buenos_limpia": (tr("Peces buenos con el agua muy limpia, veces lo de serie"), _G_AGUA, "", 0.01, 20),
    "valor_bueno": (tr("Valor desde el que un pez cuenta como bueno"), _G_AGUA, "", 1, 100000),
    "espera_sucia": (tr("Lo que tardan en picar con el agua muy sucia, veces lo de serie"), _G_AGUA, "", 0.1, 5),
    "espera_limpia": (tr("Lo que tardan en picar con el agua muy limpia, veces lo de serie"), _G_AGUA, "", 0.1, 5),
    "bolsa_max": (tr("Piezas que caben en la bolsa de basura"), _G_BOLSA, "", 1, 200),
    "coop_euros_kilo": (tr("Euros por kilo que paga la cooperativa en el contenedor"), _G_BOLSA, tr("Más uno por pieza. Con cero, no paga."), 0, 10000),
    "coop_prestigio_kilo": (tr("Prestigio por kilo si la dejas sin cobrar"), _G_BOLSA, "", 0, 100),
    "ronda_flotan": (tr("Piezas que flotan en una ronda en el mar"), _G_RONDA, "", 1, 50),
    "ronda_fondo": (tr("Piezas en el fondo en una ronda en el mar"), _G_RONDA, tr("Se suben buceando. Con cero, ninguna."), 0, 50),
    "ronda_orilla": (tr("Piezas en una ronda por la orilla de un río, un lago o un puerto"), _G_RONDA, "", 1, 50),
    "ronda_min": (tr("Metros a los que sale, como poco, una pieza en el mar"), _G_RONDA, "", 1, 2000),
    "ronda_max": (tr("Y como mucho"), _G_RONDA, "", 2, 3000),
    "orilla_min": (tr("Metros a los que sale, como poco, una pieza en la orilla"), _G_RONDA, "", 1, 500),
    "orilla_max": (tr("Y como mucho, en la orilla"), _G_RONDA, "", 2, 1000),
    "recoger_barco": (tr("Metros a los que se coge una pieza desde el barco"), _G_RONDA, "", 1, 50),
    "vel_recoger": (tr("Metros por segundo a los que hay que ir, como mucho, para cogerla desde el barco"), _G_RONDA, "", 0.5, 50),
    "recoger_nado": (tr("Metros a los que se coge nadando"), _G_RONDA, "", 0.5, 50),
    "recoger_fondo": (tr("Metros a los que se sube buceando una pieza del fondo"), _G_RONDA, "", 0.5, 50),
    "recoger_pie": (tr("Metros a los que se coge a pie, en la orilla"), _G_RONDA, "", 0.5, 50),
    "deteccion": (tr("Metros a los que se oye una pieza"), _G_RONDA, "", 10, 5000),
    "ping_min": (tr("Segundos entre un aviso de la pieza y el siguiente, muy cerca"), _G_RONDA, "", 0.1, 30),
    "ping_max": (tr("Y en el límite"), _G_RONDA, "", 0.2, 60),
    "tesoro_pct": (tr("Probabilidad de algo de valor entre la chatarra del fondo, por ciento"), _G_RONDA, "", 0, 100),
    "euros_kilo": (tr("Euros por kilo en la limpieza pagada"), _G_PAGA, tr("Sube con el rango, como los demás trabajos."), 0, 100000),
    "prima_ronda": (tr("Prima por la ronda completa"), _G_PAGA, "", 0, 1000000),
    "voluntario_pieza": (tr("Prestigio por pieza, de voluntario"), _G_PAGA, "", 0, 100),
    "voluntario_ronda": (tr("Prestigio por la ronda completa, de voluntario"), _G_PAGA, "", 0, 100),
    "vertido_min": (tr("Segundos de juego hasta que alguien tire basura, como poco"), _G_VERT, "", 10, 100000),
    "vertido_max": (tr("Y como mucho"), _G_VERT, "", 20, 200000),
    "vertido_cerca": (tr("Metros del agua a los que tienes que estar en tierra"), _G_VERT, tr("De un punto de pesca o de un embarcadero."), 5, 1000),
    "vertido_dist_min": (tr("Metros a los que tira la basura un barco, como poco"), _G_VERT, "", 5, 1000),
    "vertido_dist_max": (tr("Y como mucho"), _G_VERT, "", 10, 2000),
    "vertido_ensucia": (tr("Lo que ensucia la zona un vertido"), _G_VERT, "", 0, 100),
    "vertido_tiempo": (tr("Segundos para llegar si te encargas tú"), _G_VERT, "", 10, 3600),
    "vertido_llegar": (tr("Metros a los que cuenta que has llegado"), _G_VERT, "", 2, 200),
    "vertido_piezas": (tr("Piezas que deja lo tirado, para recoger"), _G_VERT, "", 1, 50),
    "denuncia_base": (tr("Probabilidad de que la denuncia salga bien, por ciento"), _G_VERT, tr("Antes de lo que suma tu prestigio."), 0, 100),
    "denuncia_prestigio": (tr("Lo que suma cada punto de prestigio a esa probabilidad"), _G_VERT, "", 0, 10),
    "denuncia_sube": (tr("Prestigio que da una denuncia que sale bien"), _G_VERT, "", 0, 100),
    "recompensa_min": (tr("Recompensa de la policía, como poco"), _G_VERT, tr("También la colecta de los vecinos si echas a los del camión."), 0, 1000000),
    "recompensa_max": (tr("Y como mucho"), _G_VERT, "", 0, 1000000),
    "encargarte_sube": (tr("Prestigio que da encargarte tú"), _G_VERT, "", 0, 100),
    "pelea_pct": (tr("Probabilidad de que los del camión planten cara, por ciento"), _G_VERT, "", 0, 100),
    "umbral_limpia": (tr("Lo limpia que tiene que estar una zona para que la radio lo agradezca"), _G_BALN, tr("Y que la hayas limpiado tú."), 0, 100),
    "umbral_sucia": (tr("Lo sucia que tiene que estar para que la radio se queje"), _G_BALN, "", 0, 100),
    "reabre_dias": (tr("Días que tarda en abrir un balneario después de su misión"), _G_BALN, "", 0, 365),
    "reabre_limpieza": (tr("Lo limpia que tiene que estar su zona para que abra antes"), _G_BALN, "", 0, 100),
    "bano_horas": (tr("Horas de un baño en el balneario"), _G_BALN, "", 0.25, 12),
    "bano_animo": (tr("Ánimo que da el baño"), _G_BALN, "", 0, 100),
}
_FRASES = {
    "frases_bolsa": (tr("Basura pescada, a la bolsa"), "{nombre}, {n} y {max}"), "frases_bolsa_llena": (tr("La bolsa va llena"), "{nombre}"),
    "frases_contenedor_cobras": (tr("En el contenedor, cobrando"), "{n}, {kilos} y {euros}"), "frases_contenedor_donas": (tr("En el contenedor, sin cobrar"), "{n} y {kilos}"),
    "frases_ronda_empieza": (tr("Empieza una ronda"), "{zona} y {n}"), "frases_ronda_fondo": (tr("Piezas en el fondo"), "{n}"),
    "frases_ronda_zarpa": (tr("Una ronda en el mar, desde tierra"), "{zona}"), "frases_pieza": (tr("Una pieza recogida"), "{nombre} y {kilos}"),
    "frases_pieza_fondo": (tr("Una pieza subida del fondo"), "{nombre} y {kilos}"), "frases_fondo_aviso": (tr("Hay que bucear"), "{nombre}"),
    "frases_lento": (tr("Vas demasiado deprisa"), ""), "frases_tesoro": (tr("Algo de valor entre la chatarra"), "{cosa}"),
    "frases_ronda_fin": (tr("Ronda completa"), "{zona} y {kilos}"), "frases_zona_mejora": (tr("El agua mejora"), "{zona} y {estado}"),
    "frases_zona_empeora": (tr("El agua empeora"), "{zona} y {estado}"), "frases_vertido_barco": (tr("Un barco tira basura"), "{situar}"),
    "frases_vertido_camion": (tr("Un camión tira basura"), "{situar}"), "frases_denuncia_ok": (tr("La denuncia sale bien"), "{euros}"),
    "frases_denuncia_mal": (tr("La denuncia sale mal"), ""), "frases_te_encargas": (tr("Te encargas tú"), ""), "frases_huyen": (tr("Huyen al verte"), ""),
    "frases_pelea": (tr("Plantan cara"), ""), "frases_pelea_gana": (tr("Los echas"), ""), "frases_vertido_escapa": (tr("Se han ido"), ""),
    "frases_radio_limpia": (tr("La radio agradece la limpieza"), "{lugar} y {zona}"), "frases_radio_sucia": (tr("La radio se queja del agua sucia"), "{lugar} y {zona}"),
    "frases_balneario_cerrado": (tr("Los baños, cerrados"), "{zona} y {dias}"), "frases_balneario_reabre": (tr("El balneario abre antes"), "{zona}"),
    "frases_mision": (tr("Al acabar la misión de la zona"), "{zona}"), "frases_bano": (tr("Un baño en el balneario"), "{zona} y {hora}"),
    "frases_auto_mar": (tr("Nombre de la costa de una localidad sin zona propia"), "{mapa}"), "frases_auto_rio": (tr("Nombre de su río"), "{mapa}"),
    "frases_auto_lago": (tr("Nombre de su lago"), "{mapa}"),
}
_ENTEROS = ("bolsa_max", "ronda_flotan", "ronda_fondo", "ronda_orilla", "valor_bueno", "euros_kilo", "prima_ronda", "vertido_piezas", "recompensa_min", "recompensa_max", "reabre_dias")


def _campos_ajuste():
    campos = [c("id", tr("Identificador"), req=True, defecto="general", ayuda=tr("Déjalo en general: solo se usa el primero."))]
    for k, serie in limpieza.AJ._n.items():
        e, grupo, ayuda, minimo, maximo = _NUMEROS[k]
        campos.append(c(k, e, "entero" if k in _ENTEROS else "decimal", ayuda, minimo=minimo, maximo=maximo, grupo=grupo,
                        defecto=int(serie) if float(serie).is_integer() else serie))
    for k in limpieza.AJ._l:
        e, huecos = _FRASES[k]
        campos.append(c(k, e, "textos", (tr("Una por línea; se dice una al azar. ") + (tr("Huecos: ") + huecos + "." if huecos else "")).strip(), grupo=tr("Frases")))
    return campos


DONDE = [("flota", tr("Flota en el agua")), ("fondo", tr("En el fondo del mar: se sube buceando")), ("orilla", tr("En la orilla de un río, un lago o un puerto"))]

ESQUEMAS = {
    "ajuste_limpieza": {"titulo": tr("El agua limpia: números y frases"),
                        "resumen": lambda d: tr('{get} euros el kilo, bolsa de {get2}').format(get=d.get("euros_kilo", 4), get2=d.get("bolsa_max", 12)),
                        "campos": _campos_ajuste()},
    "zona_agua": {"titulo": tr("Zona de agua"), "resumen": lambda d: tr('{get}: empieza en {get2}').format(get=d.get("nombre", "?"), get2=d.get("inicial", 45)), "campos": [
        c("id", tr("Identificador"), req=True),
        c("nombre", tr("Nombre, con su artículo"), req=True, ayuda=tr("Va en mitad de una frase: la bahía de Cala Brava, el Lago Negro.")),
        c("gente", tr("De dónde son los pescadores que la nombran"), ayuda=tr("Para la radio: los pescadores de Cala Brava.")),
        c("inicial", tr("Lo limpia que está al empezar, de 0 a 100"), "decimal", minimo=0, maximo=100, defecto=45),
        c("sitios", tr("Dónde está"), "lista", tr("Una zona puede estar en varias localidades: la bahía, en el mar y en el pueblo de la costa. Un sitio con posición manda sobre uno sin ella."), sub="sitio_agua"),
        c("mision", tr("Misión de la zona"), "ref", tr("Al acabarla, su balneario tarda unos días en abrir los baños, menos si se limpia la zona. Como «Aguas turbias»."), ref="mision"),
        c("balneario", tr("Balneario de la zona"), "ref", tr("Un hotel. Sus baños, cerrados después de la misión, abren antes si la zona se limpia; luego son gratis para quien la hizo."), ref="lugar")]},
    "sitio_agua": {"titulo": tr("Sitio de una zona de agua"), "resumen": lambda d: f"{d.get('mapa', '?')}" + (f" {d.get('xy')}" if d.get("xy") else ""), "campos": [
        c("mapa", tr("Localidad"), "ref", ref="mapa", req=True, defecto="mar"),
        c("agua", tr("Qué agua"), "opcion", tr("Sin valor, cualquiera de esa localidad."), ops=list(__import__("juego.extras", fromlist=["x"]).AGUAS)),
        c("xy", tr("Centro"), "par", tr("Solo en un mar: la zona es un círculo. Sin valor, toda la localidad."), etiquetas=(tr("Centro: metros al este"), tr("Centro: metros al norte")), decimal=True),
        c("radio", tr("Metros alrededor del centro"), "decimal", minimo=5, maximo=10000, defecto=300),
        c("lugar", tr("Lugar de la orilla"), "ref", tr("En tierra, donde se reparte la basura de una ronda: un punto de pesca. Sin valor, el punto de pesca o el embarcadero más cercano."), ref="lugar")]},
    "basura_ronda": {"titulo": tr("Basura de las rondas de limpieza"), "resumen": lambda d: tr('{get}: {get2} kilos').format(get=d.get("nombre", "?"), get2=d.get("kg", 1)), "campos": [
        c("id", tr("Identificador"), req=True), c("nombre", tr("Cómo se dice, con su artículo"), req=True),
        c("kg", tr("Kilos que pesa"), "decimal", tr("Cada pieza pesa algo más o algo menos. Se paga por kilo."), minimo=0.05, maximo=10000, defecto=1, req=True),
        c("donde", tr("Dónde sale"), "refs", tr("Una o varias."), ref="donde_basura", req=True),
        c("aguas", tr("En qué aguas"), "refs", tr("Sin marcar ninguna, en todas."), ref="agua"),
        c("peso", tr("Frecuencia"), "decimal", tr("Cuanto más alto, más veces sale."), minimo=0.01, maximo=1000, defecto=5),
        c("objetos", tr("Lo de valor que puede esconder"), "refs", tr("Solo la del fondo. Sin marcar ninguno, lo que sale buceando."), ref="objeto_valor")]},
}
SECCIONES = [("limpieza", tr("El agua limpia: números y frases"), "ajuste_limpieza"), ("aguas_limpieza", tr("Zonas de agua"), "zona_agua"),
             ("basuras", tr("Basura de las rondas de limpieza"), "basura_ronda")]
CAMPO_PEZ = c("basura", tr("Es basura: kilos que pesa"), "decimal",
              tr("Con un valor, no es un pez: con el agua limpia activada, va a la bolsa de basura y se deja en un contenedor. Pica más cuanto más sucia está el agua."), minimo=0, maximo=1000)


def aplicar(esquemas, secciones):
    esquemas.update(ESQUEMAS)
    if not any(cp["k"] == "basura" for cp in esquemas["pez"]["campos"]):
        esquemas["pez"]["campos"].append(dict(CAMPO_PEZ))
    pos = next((k for k, x in enumerate(secciones) if x[0] == "peces"), len(secciones) - 1) + 1
    secciones[pos:pos] = SECCIONES
