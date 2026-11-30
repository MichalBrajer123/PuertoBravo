"""Esquema del editor para la información táctica y el mercado negro (versión 1.8.1; data/datos/tactica.json,
juego/tactica.py): los números y las frases, lo que se ve dentro de los coches aparcados, las mercancías y los contactos de
los encargos de suministro y lo que se paga en cada barrio; y lo que se añade al alquiler de las casas (los muebles)."""
from juego.i18n import tr
from juego import tactica


def c(k, e, t="texto", ayuda="", **kw):
    d = {"k": k, "e": e, "t": t, "ayuda": ayuda}
    d.update(kw)
    return d


_G_INFO = tr("Información táctica")
_G_VENT = tr("La ventanilla")
_G_RECE = tr("Receptadores y reventa")
_G_SUMI = tr("Encargos de suministro")
_G_PROD = tr("Asaltar y producir")

# clave: (etiqueta, grupo, ayuda, mínimo, máximo)
_NUMEROS = {
    "semaforo_metros": (tr("Metros hasta los que se dice el semáforo de delante"), _G_INFO, tr("Más lejos, solo se dice que todavía está lejos."), 20, 2000),
    "patrulla_metros": (tr("Metros hasta los que se dice la patrulla más cercana"), _G_INFO, "", 20, 5000),
    "viene_grados": (tr("Grados de margen para decir que una patrulla viene hacia ti o se aleja"), _G_INFO, "", 5, 90),
    "ventanilla_metros": (tr("Metros a los que se mira por la ventanilla"), _G_VENT, "", 1, 30),
    "asiento_prob": (tr("Coches aparcados con algo de valor a la vista, por ciento"), _G_VENT, "", 0, 100),
    "sin_seguro_prob": (tr("Coches aparcados sin el seguro echado, por ciento"), _G_VENT, tr("Se suben sin forzar la cerradura."), 0, 100),
    "golpeado_prob": (tr("Coches aparcados con algún golpe, por ciento"), _G_VENT, tr("Valen menos en el desguace."), 0, 100),
    "golpeado_min": (tr("Lo peor que está uno con golpes, por ciento de su salud"), _G_VENT, "", 1, 100),
    "romper_segundos": (tr("Segundos para romper la ventanilla pulsando otra vez"), _G_VENT, "", 1, 30),
    "romper_puntos": (tr("Búsqueda por romper una ventanilla, si te ven"), _G_VENT, "", 0, 20),
    "romper_alarma_puntos": (tr("Búsqueda por romperla con alarma"), _G_VENT, tr("Con alarma te buscan aunque nadie lo vea."), 0, 20),
    "mirar_policia_metros": (tr("Metros a los que un agente te ve mirar y te avisa"), _G_VENT, "", 0, 200),
    "receptadores_robos": (tr("Vehículos robados hasta que te llaman los receptadores"), _G_RECE, tr("Con cero, desde el principio."), 0, 1000),
    "por_desguace": (tr("Modelos que busca cada desguace al día"), _G_RECE, "", 1, 20),
    "prima_min": (tr("Prima del receptador, como poco, por ciento"), _G_RECE, "", 0, 500),
    "prima_max": (tr("Y como mucho"), _G_RECE, "", 0, 1000),
    "reventa_min": (tr("Lo que se paga en un barrio, como poco, por ciento de su media"), _G_RECE, tr("Cambia cada día."), 1, 500),
    "reventa_max": (tr("Y como mucho"), _G_RECE, "", 1, 1000),
    "reventa_calle_pct": (tr("Lo que se paga en la calle por la mercancía de los encargos, por ciento de su precio"), _G_RECE, "", 1, 500),
    "reventa_lote": (tr("Unidades que se venden de una vez en la calle"), _G_RECE, "", 1, 500),
    "reventa_horas": (tr("Horas que lleva venderlas"), _G_RECE, "", 0.1, 24),
    "reventa_riesgo": (tr("Probabilidad de que alguien avise a la policía al vender mercancía ilegal, por ciento"), _G_RECE, "", 0, 100),
    "ofertas_dia": (tr("Encargos que ofrecen los contactos cada día"), _G_SUMI, "", 1, 10),
    "plazo_min": (tr("Días de plazo, como poco"), _G_SUMI, "", 1, 60),
    "plazo_max": (tr("Y como mucho"), _G_SUMI, "", 1, 90),
    "paga_pct": (tr("Lo que paga el contacto, por ciento del precio de la mercancía"), _G_SUMI, "", 10, 2000),
    "retraso_pct": (tr("Lo que paga si llegas tarde, por ciento de lo hablado"), _G_SUMI, "", 0, 100),
    "gracia_dias": (tr("Días de gracia pasado el plazo"), _G_SUMI, tr("Pasados estos, el encargo se pierde."), 0, 30),
    "reputacion_entrega": (tr("Fama en la calle por entregar uno de mercancía ilegal"), _G_SUMI, tr("Con una legal, la mitad en prestigio con los vecinos."), 0, 50),
    "reputacion_renuncia": (tr("Fama que pierdes al renunciar"), _G_SUMI, "", 0, 50),
    "reputacion_perdido": (tr("Fama que pierdes si se pierde por no entregarlo"), _G_SUMI, "", 0, 50),
    "investigar_coste": (tr("Lo que cuesta preguntar quién guarda la mercancía"), _G_SUMI, "", 0, 100000),
    "investigar_horas": (tr("Horas que lleva preguntarlo"), _G_SUMI, "", 0.1, 24),
    "compra_min": (tr("Precio de compra, como poco, por ciento del de la mercancía"), _G_SUMI, tr("Cambia cada día y en cada sitio."), 1, 1000),
    "compra_max": (tr("Y como mucho"), _G_SUMI, "", 1, 2000),
    "compra_riesgo": (tr("Probabilidad de que quien vende mercancía ilegal sea un chivato, por ciento"), _G_SUMI, "", 0, 100),
    "asalto_guardias_min": (tr("Vigilantes de un almacén, como poco"), _G_PROD, "", 1, 20),
    "asalto_guardias_max": (tr("Y como mucho"), _G_PROD, "", 1, 30),
    "asalto_busqueda": (tr("Nivel de búsqueda al asaltar un almacén"), _G_PROD, "", 1, 5),
    "asalto_min_pct": (tr("Mercancía que te llevas, como poco, por ciento de la que falta"), _G_PROD, "", 1, 1000),
    "asalto_max_pct": (tr("Y como mucho"), _G_PROD, tr("Lo que sobra se vende en la calle."), 1, 2000),
    "producir_lote": (tr("Unidades de un lote al producir"), _G_PROD, "", 1, 500),
    "producir_horas": (tr("Horas que lleva un lote, con cuidado"), _G_PROD, tr("A toda prisa, la mitad."), 0.1, 48),
    "producir_coste_pct": (tr("Lo que cuesta el material, por ciento del precio de la mercancía"), _G_PROD, "", 0, 500),
    "producir_fallo": (tr("Probabilidad de que se estropee parte del lote con cuidado, por ciento"), _G_PROD, "", 0, 100),
    "prisa_fallo": (tr("Y a toda prisa"), _G_PROD, "", 0, 100),
    "fallo_pierde_pct": (tr("Lo que se pierde del lote cuando se estropea, por ciento"), _G_PROD, "", 1, 100),
}
_FRASES = {
    "modelos_receptador": (tr("Modelos que pueden buscar los receptadores"), tr("Un identificador de vehículo por línea.")),
    "colores": (tr("Colores de los coches aparcados"), ""),
    "frases_semaforo": (tr("El semáforo de delante"), "{calle}, {metros}, {hacia}, {color} y {segundos}"),
    "frases_semaforo_aqui": (tr("El semáforo del cruce en el que estás"), "{calle}, {color}, {hacia} y {segundos}"),
    "frases_sin_semaforo": (tr("No hay más semáforos"), "{hacia} y {localidad}"),
    "frases_lejos": (tr("El semáforo de delante, aún lejos"), "{hacia} y {metros}"),
    "frases_sin_policia": (tr("Nadie te busca"), ""),
    "frases_patrulla": (tr("La patrulla más cercana"), "{metros}, {direccion} y {movimiento}"),
    "frases_agente": (tr("El agente más cercano"), "{metros} y {direccion}"),
    "frases_nadie_cerca": (tr("Ninguna patrulla cerca"), "{metros}"),
    "frases_te_tienen": (tr("Te tienen a la vista"), "{metros} y {segundos}"),
    "frases_despistando": (tr("Los estás despistando"), "{segundos}"),
    "frases_helicoptero": (tr("El helicóptero te tiene"), ""),
    "frases_radar": (tr("El radar te sigue"), ""),
    "frases_servidor_despiste": (tr("En un servidor"), ""),
    "frases_ventanilla": (tr("Mirar por la ventanilla"), "{modelo}, {color}, {estado}, {alarma}, {puerta} y {dentro}"),
    "frases_nada_dentro": (tr("Nada dentro"), ""),
    "frases_algo_dentro": (tr("Algo de valor dentro"), "{objeto} y {donde}"),
    "frases_policia_mira": (tr("Un agente te ve mirar"), ""),
    "frases_rompes": (tr("Rompes la ventanilla"), "{objeto}"),
    "frases_al_robar": (tr("Lo de dentro, al robar el coche"), "{objeto}"),
    "frases_receptadores": (tr("Te llaman los receptadores"), ""),
    "frases_receptador_venta": (tr("Vendes lo que buscaba el receptador"), "{prima} y {modelo}"),
    "frases_oferta": (tr("Un encargo que se ofrece"), "{contacto}, {cantidad}, {unidades}, {mercancia}, {plazo} y {paga}"),
    "frases_acepta": (tr("Aceptas un encargo"), "{contacto}, {cantidad}, {unidades}, {mercancia}, {plazo} y {lugar}"),
    "frases_investigar": (tr("Te dicen quién la guarda"), "{lugar}, {mercancia} y {guardias}"),
    "frases_asalto": (tr("Empieza el asalto"), "{mercancia}"),
    "frases_asalto_botin": (tr("Cargas la mercancía del almacén"), "{n}, {unidades}, {mercancia}, {total}, {cantidad} y {contacto}"),
    "frases_compra": (tr("Compras mercancía"), "{n}, {unidades}, {mercancia}, {euros}, {total} y {cantidad}"),
    "frases_chivato": (tr("Quien vende es un chivato"), ""),
    "frases_produce": (tr("Produces mercancía"), "{n}, {unidades}, {mercancia}, {total}, {cantidad} y {hora}"),
    "frases_produce_mal": (tr("Se estropea parte del lote"), "{n}, {unidades}, {mercancia}, {total} y {cantidad}"),
    "frases_entrega": (tr("Entregas a tiempo"), "{contacto}, {cantidad}, {unidades}, {mercancia} y {paga}"),
    "frases_entrega_tarde": (tr("Entregas tarde"), "{contacto}, {cantidad}, {unidades}, {mercancia} y {paga}"),
    "frases_perdido": (tr("Se pierde el encargo"), "{contacto} y {mercancia}"),
    "frases_renuncia": (tr("Renuncias al encargo"), "{contacto} y {mercancia}"),
    "frases_reventa": (tr("Vendes en la calle"), "{n}, {unidades}, {mercancia}, {barrio}, {euros} y {quedan}"),
    "frases_reventa_policia": (tr("Alguien avisa a la policía al vender"), ""),
}
_DECIMALES = ("reventa_horas", "investigar_horas", "producir_horas", "romper_puntos", "romper_alarma_puntos")


def _campos_ajuste():
    campos = [c("id", tr("Identificador"), req=True, defecto="general", ayuda=tr("Déjalo en general: solo se usa el primero."))]
    for k, serie in tactica.AJ._n.items():
        e, grupo, ayuda, minimo, maximo = _NUMEROS[k]
        campos.append(c(k, e, "decimal" if k in _DECIMALES else "entero", ayuda, minimo=minimo, maximo=maximo, grupo=grupo,
                        defecto=int(serie) if float(serie).is_integer() else serie))
    for k in tactica.AJ._l:
        e, huecos = _FRASES[k]
        if k.startswith("frases_"):
            ayuda = (tr("Una por línea; se dice una al azar. ") + (tr("Huecos: ") + huecos + "." if huecos else "")).strip()
        else:
            ayuda = huecos or tr("Uno por línea.")
        campos.append(c(k, e, "textos", ayuda, grupo=tr("Frases") if k.startswith("frases_") else tr("Listas")))
    return campos


ESQUEMAS = {
    "ajuste_tactica": {"titulo": tr("Información táctica y mercado negro: números y frases"),
                       "resumen": lambda d: tr('{get} encargos al día, prima de {get2} a {get3} por ciento').format(get=d.get("ofertas_dia", 2), get2=d.get("prima_min", 25), get3=d.get("prima_max", 70)),
                       "campos": _campos_ajuste()},
    "a_la_vista": {"titulo": tr("Lo que se ve dentro de un coche aparcado"), "resumen": lambda d: f"{d.get('objeto', '?')} {d.get('donde', '')}".strip(), "campos": [
        c("id", tr("Identificador"), req=True),
        c("objeto", tr("Objeto de valor"), "ref", tr("Va a la mochila al robar el coche o al romper la ventanilla, y se vende en una casa de empeños."), ref="objeto_valor", req=True),
        c("donde", tr("Dónde se ve"), ayuda=tr("En mitad de una frase: en el asiento de atrás.")),
        c("peso", tr("Frecuencia"), "decimal", tr("Cuanto más alto, más veces sale."), minimo=0.01, maximo=1000, defecto=2)]},
    "mercancia": {"titulo": tr("Mercancía de los encargos de suministro"), "resumen": lambda d: tr('{get}: {get2} euros').format(get=d.get("nombre", "?"), get2=d.get("precio", 0)), "campos": [
        c("id", tr("Identificador"), req=True),
        c("nombre", tr("Nombre, sin artículo"), req=True, ayuda=tr("Va en mitad de una frase: veinte cartones de tabaco de contrabando.")),
        c("unidad", tr("Una unidad"), req=True, ayuda=tr("cartón, caja, saco...")),
        c("unidades", tr("Varias unidades"), req=True, ayuda=tr("cartones, cajas, sacos...")),
        c("precio", tr("Precio de una unidad"), "entero", tr("De él salen lo que paga el contacto, lo que cuesta comprarla o producirla y lo que se paga en la calle."), minimo=1, maximo=1000000, defecto=20, req=True),
        c("ilegal", tr("Es ilegal"), "si_no", tr("Comprarla o venderla en la calle tiene su riesgo, y lo que pagan es dinero negro.")),
        c("compra_en", tr("Tipos de lugar donde se compra"), "textos", tr("Uno por línea: taberna, tienda, taller... Sin ninguno, no se compra.")),
        c("asalto_en", tr("Tipos de lugar que la guardan, para asaltarlos"), "textos", tr("Uno por línea. Sin ninguno, no se asalta.")),
        c("produce_en", tr("Tipos de lugar tuyos donde se produce"), "textos", tr("Uno por línea: casa, negocio, taller... Tienen que ser tuyos o tomados. Sin ninguno, no se produce.")),
        c("cantidad_min", tr("Cantidad que se pide, como poco"), "entero", minimo=1, maximo=10000, defecto=5),
        c("cantidad_max", tr("Y como mucho"), "entero", minimo=1, maximo=10000, defecto=15),
        c("guardia", tr("Quién la guarda"), "ref", tr("El tipo de enemigo de los vigilantes del almacén."), ref="tipo_enemigo"),
        c("desc", tr("Descripción"), ayuda=tr("Lo que es y dónde se consigue: se lee en el móvil."))]},
    "contacto_suministro": {"titulo": tr("Contacto que hace encargos de suministro"), "resumen": lambda d: f"{d.get('nombre', '?')}", "campos": [
        c("id", tr("Identificador"), req=True),
        c("nombre", tr("Nombre"), req=True, ayuda=tr("Como se le nombra en una frase: Ramón el Pirata, el Tuercas.")),
        c("lugar", tr("Dónde se le entrega"), "ref", tr("Un lugar de cualquier localidad. Sin lugar que exista, no hace encargos."), ref="lugar", req=True),
        c("mercancias", tr("Qué pide"), "textos", tr("Un identificador de mercancía por línea. Sin ninguno, cualquiera."))]},
    "mercado_barrio": {"titulo": tr("Lo que se paga en un barrio"), "resumen": lambda d: tr('{get}: {get2} por ciento').format(get=d.get("barrio", "?"), get2=d.get("factor", 100)), "campos": [
        c("id", tr("Identificador"), req=True),
        c("barrio", tr("Identificador del barrio"), req=True, ayuda=tr("El de un barrio de cualquier localidad: playa, torres, sl_campus...")),
        c("factor", tr("Lo que se paga, por ciento de la media"), "decimal", tr("Cien es lo de siempre; cada día sube o baja un poco."), minimo=1, maximo=1000, defecto=100),
        c("nota", tr("Cómo es el barrio para vender"), ayuda=tr("Se dice en el móvil: zona de fiesta, se paga bien."))]},
}
SECCIONES = [("tactica", tr("Información táctica y mercado negro: números y frases"), "ajuste_tactica"),
             ("a_la_vista", tr("Lo que se ve dentro de los coches aparcados"), "a_la_vista"),
             ("mercancias", tr("Mercancías de los encargos de suministro"), "mercancia"),
             ("contactos_suministro", tr("Contactos de los encargos de suministro"), "contacto_suministro"),
             ("mercado_barrios", tr("Lo que se paga en cada barrio"), "mercado_barrio")]
CAMPOS_ALQUILER = [
    c("muebles_milesimas", tr("Lo que suman los muebles a la renta al día, en milésimas de lo que costaron"), "decimal",
      tr("Ocho milésimas de unos muebles de 3000 euros son 24 euros más al día."), minimo=0, maximo=100, defecto=8),
    c("muebles_tope_pct", tr("Lo que suman los muebles como mucho, por ciento de la renta de la casa vacía"), "entero", minimo=0, maximo=1000, defecto=80),
    c("inquilinos_amueblada", tr("Quién alquila una casa amueblada"), "textos", tr("Uno por línea, con su artículo."), grupo=tr("Frases")),
]


def aplicar(esquemas, secciones):
    esquemas.update(ESQUEMAS)
    alq = esquemas.get("ajuste_alquiler")
    if alq is not None:
        tengo = {cp["k"] for cp in alq["campos"]}
        pos = next((k for k, cp in enumerate(alq["campos"]) if cp["k"] == "inquilinos"), len(alq["campos"]))
        nuevos = [dict(cp) for cp in CAMPOS_ALQUILER if cp["k"] not in tengo]
        alq["campos"][pos:pos] = nuevos
    pos = next((k for k, x in enumerate(secciones) if x[0] == "desguace"), len(secciones) - 1) + 1
    secciones[pos:pos] = SECCIONES
