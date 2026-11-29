"""Esquema del editor para los museos y el cementerio (versión 1.8.1; data/datos/museos.json, juego/museos.py): los números y
las frases, los museos, sus salas y sus piezas, los grupos de visitantes, las exposiciones, lo que el museo compra, los
recuerdos del padre y los cementerios."""
from juego.i18n import tr
from juego import museos


def c(k, e, t="texto", ayuda="", **kw):
    d = {"k": k, "e": e, "t": t, "ayuda": ayuda}
    d.update(kw)
    return d


_G_VISITA = tr("La visita")
_G_TRABAJO = tr("El trabajo de conservador")
_G_GOLPE = tr("El golpe desde dentro")
_G_CEM = tr("El cementerio")

# clave: (etiqueta, grupo, ayuda, mínimo, máximo)
_NUMEROS = {
    "entrada": (tr("Precio de la entrada de un museo que no dice el suyo"), _G_VISITA, tr("Con cero, gratis."), 0, 1000),
    "abre": (tr("Hora a la que abre un museo que no dice la suya"), _G_VISITA, "", 0, 23),
    "cierra": (tr("Hora a la que cierra"), _G_VISITA, "", 1, 24),
    "seg_corto": (tr("Segundos reales de un momento corto de una escena"), _G_VISITA, tr("Lo que se espera antes de pasar al siguiente. Con Intro se pasa antes."), 0.5, 60),
    "seg_medio": (tr("Segundos de un momento normal"), _G_VISITA, "", 0.5, 60),
    "seg_largo": (tr("Segundos de un momento largo"), _G_VISITA, "", 0.5, 120),
    "visita_horas": (tr("Horas que dura la visita"), _G_VISITA, "", 0.1, 12),
    "visita_animo": (tr("Ánimo que da una visita, una vez al día"), _G_VISITA, "", 0, 100),
    "planetario_precio": (tr("Precio del planetario"), _G_VISITA, "", 0, 1000),
    "planetario_horas": (tr("Horas que dura una sesión del planetario"), _G_VISITA, "", 0.1, 6),
    "planetario_animo": (tr("Ánimo que da el planetario, una vez al día"), _G_VISITA, "", 0, 100),
    "cita_afinidad": (tr("Afinidad que suma cada gesto con tu pareja en la visita"), _G_VISITA, "", 0, 100),
    "turno_horas": (tr("Horas que dura un turno en el museo"), _G_TRABAJO, "", 0.25, 12),
    "propina_max": (tr("Propina máxima de cada visitante, en euros"), _G_TRABAJO, tr("Solo los grupos que dejan propina."), 0, 1000),
    "fama_inicial": (tr("Fama con la que empieza cada museo, de 0 a 100"), _G_TRABAJO, "", 0, 100),
    "fama_visita": (tr("Fama que gana o pierde el museo con una visita guiada"), _G_TRABAJO, "", 0, 100),
    "fama_expo": (tr("Fama que gana el museo con una buena exposición"), _G_TRABAJO, "", 0, 100),
    "humedad_min": (tr("Humedad buena de una sala: desde"), _G_TRABAJO, "", 0, 100),
    "humedad_max": (tr("Humedad buena: hasta"), _G_TRABAJO, "", 0, 100),
    "temp_min": (tr("Temperatura buena: desde"), _G_TRABAJO, "", -10, 50),
    "temp_max": (tr("Temperatura buena: hasta"), _G_TRABAJO, "", -10, 50),
    "expo_dias_min": (tr("Días hasta la inauguración, como poco"), _G_TRABAJO, "", 1, 60),
    "expo_dias_max": (tr("Días hasta la inauguración, como mucho"), _G_TRABAJO, "", 1, 60),
    "expo_publico": (tr("Visitantes de una inauguración normal"), _G_TRABAJO, "", 1, 100000),
    "expo_prima": (tr("Prima por una buena exposición, en euros"), _G_TRABAJO, "", 0, 100000),
    "tasar_falso_pct": (tr("Probabilidad de que lo que traen a vender sea falso, por ciento"), _G_TRABAJO, "", 0, 100),
    "tasar_engano_pct": (tr("Probabilidad de que una comprobación engañe, por ciento"), _G_TRABAJO, "", 0, 100),
    "donar_prestigio": (tr("Prestigio de una donación que no dice el suyo"), _G_TRABAJO, "", 0, 100),
    "ladron_pct": (tr("Probabilidad de que alguien entre a robar en una guardia, por ciento"), _G_TRABAJO, "", 0, 100),
    "guardia_dano": (tr("Salud que quita el ladrón si te alcanza"), _G_TRABAJO, "", 0, 100),
    "guardia_desde": (tr("Hora desde la que se hace la guardia de noche"), _G_TRABAJO, "", 0, 23),
    "guardia_hasta": (tr("Hora hasta la que se hace"), _G_TRABAJO, "", 0, 23),
    "golpe_fama": (tr("Fama en la calle desde la que aparece el Tasador"), _G_GOLPE, tr("Además hay que ser conservador o más."), 0, 100),
    "golpe_parte": (tr("Tu parte del valor de la pieza, por ciento"), _G_GOLPE, "", 1, 100),
    "golpe_pillado_pct": (tr("Probabilidad de que la policía llegue a ti, por ciento"), _G_GOLPE, tr("Sube con lo que se arriesgue en el plan."), 0, 100),
    "golpe_puntos": (tr("Puntos de búsqueda si te pillan"), _G_GOLPE, "", 0.1, 100),
}
_FRASES = {
    "frases_entrar": (tr("Al entrar en un museo"), "{museo}"), "frases_cerrado": (tr("El museo está cerrado"), "{museo} y {abre}"),
    "frases_descanso": (tr("Día de descanso del museo"), "{dia} y {museo}"), "frases_audioguia": (tr("Te dan la audioguía"), "{museo}"),
    "frases_fin_visita": (tr("Acaba la visita"), ""), "frases_pista": (tr("Oyes una pista del Tuerto"), ""),
    "frases_pistas_todas": (tr("Tienes todas las pistas"), ""), "frases_tesoro": (tr("Encuentras el sextante del Tuerto"), ""),
    "frases_planetario": (tr("Empieza el planetario"), ""), "frases_planetario_fin": (tr("Acaba el planetario"), ""),
    "frases_cita": (tr("Lo que hace tu pareja en la visita"), "{n} y {pieza}"), "frases_grupo_fin": (tr("Acaba una visita guiada"), "{nota}"),
    "frases_propinas": (tr("Propinas del grupo"), "{euros}"), "frases_respuesta_bien": (tr("Contestas bien al grupo"), ""),
    "frases_respuesta_mal": (tr("Contestas mal al grupo"), ""), "frases_respuesta_consulta": (tr("Dices que lo consultas"), ""),
    "frases_pieza_llega": (tr("Conservación: llega una pieza"), "{pieza}"), "frases_clima": (tr("Conservación: el higrómetro"), "{sala}, {humedad} y {temp}"),
    "frases_dano": (tr("Conservación: un daño"), "{sala}"), "frases_turno_fin": (tr("Acaba el turno"), "{nota}"),
    "frases_guardia": (tr("Guardia: empieza"), ""), "frases_ruido": (tr("Guardia: un ruido"), "{sala}"),
    "frases_guardia_tranquila": (tr("Guardia: noche tranquila"), ""), "frases_policia": (tr("Guardia: llega la policía"), "{sala}"),
    "frases_ladron_huye": (tr("Guardia: el ladrón huye"), ""), "frases_ladron_golpea": (tr("Guardia: el ladrón te golpea"), "{pieza}"),
    "frases_ladron_roba": (tr("Guardia: el ladrón se lleva algo"), "{pieza}"),
    "frases_expo_fijada": (tr("Exposición: se fija la fecha"), "{titulo} y {dia}"), "frases_expo_inaugura": (tr("Exposición: la inauguración"), "{director}, {gente} y {titulo}"),
    "frases_expo_buena": (tr("Exposición: un éxito"), "{titulo} y {euros}"), "frases_expo_mala": (tr("Exposición: pasa sin pena ni gloria"), "{titulo}"),
    "vendedores": (tr("Quién trae algo a vender"), ""), "frases_vendedor": (tr("Tasación: el vendedor"), "{vendedor}, {objeto} y {euros}"),
    "pistas_autentico": (tr("Tasación: las tres comprobaciones de algo auténtico, en orden: el peso, la pátina y las marcas"), ""),
    "pistas_falso": (tr("Tasación: las tres comprobaciones de algo falso, en el mismo orden"), ""),
    "frases_tasar_bien": (tr("Tasación: aciertas"), ""), "frases_tasar_mal": (tr("Tasación: te equivocas"), ""),
    "frases_donas": (tr("Donas algo al museo"), "{objeto} y {sala}"), "frases_vendes": (tr("Vendes algo al museo"), "{objeto}, {euros} y {sala}"),
    "frases_tasador": (tr("Golpe: el Tasador"), ""), "frases_golpe_noche": (tr("Golpe: la noche"), ""),
    "frases_golpe_bien": (tr("Golpe: sale bien"), "{pieza} y {euros}"), "frases_golpe_alarma": (tr("Golpe: salta la alarma"), ""),
    "frases_golpe_pillado": (tr("Golpe: la policía llega a ti"), ""), "frases_golpe_limpio": (tr("Golpe: nadie sospecha"), ""),
}
_NUMEROS_CEM = {
    "abre": (tr("Hora a la que abre"), "", 0, 23), "cierra": (tr("Hora a la que cierra"), "", 1, 24),
    "flores_precio": (tr("Precio de las flores"), tr("Con cero, gratis."), 0, 1000), "flores_animo": (tr("Ánimo que dan las flores, una vez al día"), "", 0, 100),
    "tumba_animo": (tr("Ánimo que da limpiar la lápida, hablarle o un recuerdo nuevo, una vez al día cada cosa"), "", 0, 100),
    "tumba_horas": (tr("Horas de la visita a la tumba"), "", 0.1, 12), "banco_animo": (tr("Ánimo que da sentarse en un banco, una vez al día"), "", 0, 100),
}
_FRASES_CEM = {
    "padre": (tr("Nombre del padre"), "{apellido}"), "frases_entrar": (tr("Al entrar en el cementerio"), ""), "frases_cerrado": (tr("El cementerio está cerrado"), "{abre}"),
    "frases_tumba": (tr("Al llegar a la tumba"), "{padre}"), "frases_flores": (tr("Le dejas flores"), ""), "frases_limpiar": (tr("Limpias la lápida"), ""),
    "frases_hablar": (tr("Le hablas"), ""), "frases_hablar_final": (tr("Le hablas con la historia acabada"), ""),
    "frases_recuerdo_nuevo": (tr("Hay un recuerdo nuevo"), ""), "frases_sin_recuerdo": (tr("No hay recuerdos nuevos"), ""), "frases_banco": (tr("Te sientas en un banco"), ""),
}
_ENTEROS = ("entrada", "abre", "cierra", "planetario_precio", "propina_max", "humedad_min", "humedad_max", "temp_min", "temp_max", "expo_dias_min", "expo_dias_max",
            "expo_publico", "expo_prima", "guardia_desde", "guardia_hasta", "flores_precio")


def _campos(aj, numeros, frases, con_grupo=True):
    campos = [c("id", tr("Identificador"), req=True, defecto="general", ayuda=tr("Déjalo en general: solo se usa el primero."))]
    for k, serie in aj._n.items():
        if con_grupo:
            e, grupo, ayuda, minimo, maximo = numeros[k]
        else:
            (e, ayuda, minimo, maximo), grupo = numeros[k], tr("Números")
        campos.append(c(k, e, "entero" if k in _ENTEROS else "decimal", ayuda, minimo=minimo, maximo=maximo, grupo=grupo,
                        defecto=int(serie) if float(serie).is_integer() else serie))
    for k in aj._l:
        e, huecos = frases[k]
        campos.append(c(k, e, "textos", (tr("Una por línea; se dice una al azar. ") + (tr("Huecos: ") + huecos + "." if huecos else "")).strip(), grupo=tr("Frases")))
    return campos


DIAS = [(d, tr(d)) for d in museos.DIAS]
PUBLICOS = [("escolares", tr("Los colegios")), ("turistas", tr("Los turistas")), ("vecinos", tr("Los vecinos"))]
_G_DATOS = tr("Datos")
_G_GUIA = tr("Visita guiada")

ESQUEMAS = {
    "ajuste_museo": {"titulo": tr("Los museos: números y frases"),
                     "resumen": lambda d: tr('entrada de {get} euros').format(get=d.get("entrada", 6)), "campos": _campos(museos.AJ, _NUMEROS, _FRASES)},
    "ajuste_cementerio": {"titulo": tr("El cementerio: números y frases"),
                          "resumen": lambda d: tr('flores de {get} euros').format(get=d.get("flores_precio", 8)), "campos": _campos(museos.CEM, _NUMEROS_CEM, _FRASES_CEM, False)},
    "museo": {"titulo": tr("Museo"), "resumen": lambda d: tr('{get}: {get2}').format(get=d.get("lugar", "?"), get2=d.get("nombre", "?")), "campos": [
        c("id", tr("Identificador"), req=True),
        c("lugar", tr("Lugar del mapa"), "ref", tr("El lugar que ya está en el mapa. Al entrar, abre el museo."), ref="lugar", req=True),
        c("nombre", tr("Nombre, con su artículo"), req=True, ayuda=tr("Como el Museo del Mar.")),
        c("director", tr("Quién lo dirige, con su artículo"), ayuda=tr("Corta la cinta en las inauguraciones.")),
        c("abre", tr("Hora a la que abre"), "entero", minimo=0, maximo=23, defecto=10),
        c("cierra", tr("Hora a la que cierra"), "entero", minimo=1, maximo=24, defecto=20),
        c("descanso", tr("Día que cierra por descanso"), "opcion", tr("Sin valor, abre todos los días."), ops=DIAS),
        c("entrada", tr("Precio de la entrada"), "entero", minimo=0, maximo=1000, defecto=6),
        c("bienvenida", tr("Lo que dice la audioguía al empezar"), "largo"),
        c("planetario", tr("Sesiones del planetario"), "textos", tr("Una hora por línea, como 17:00. Sin ninguna, no tiene planetario.")),
        c("planetario_partes", tr("Lo que se cuenta en el planetario, por partes"), "textos", tr("Una parte por línea, en orden.")),
        c("golpe_pieza", tr("La pieza que quiere el Tasador"), "ref", tr("La joya del museo, para el golpe desde dentro. Sin valor, no hay golpe."), ref="pieza_museo"),
        c("golpe_valor", tr("Lo que vale esa pieza en el mercado negro"), "entero", minimo=0, maximo=10000000, defecto=20000)]},
    "sala_museo": {"titulo": tr("Sala de un museo"), "resumen": lambda d: tr('{get}: {get2}').format(get=d.get("museo", "?"), get2=d.get("nombre", "?")), "campos": [
        c("id", tr("Identificador"), req=True), c("museo", tr("Museo"), "ref", ref="museo", req=True),
        c("nombre", tr("Nombre, con su artículo"), req=True, ayuda=tr("En minúscula: la sala de la ballena.")),
        c("intro", tr("Cómo es, al entrar"), "largo"),
        c("sonido", tr("Sonido al entrar"), "ref", tr("Sin valor, unos pasos."), ref="sonido")]},
    "pieza_museo": {"titulo": tr("Pieza de un museo"), "resumen": lambda d: tr('{get}: {get2}').format(get=d.get("sala", "?"), get2=d.get("nombre", "?")), "campos": [
        c("id", tr("Identificador"), req=True), c("sala", tr("Sala"), "ref", ref="sala_museo", req=True),
        c("nombre", tr("Nombre"), req=True), c("texto", tr("Lo que cuenta la audioguía"), "largo", req=True),
        c("pregunta", tr("Lo que pregunta un visitante"), grupo=_G_GUIA, ayuda=tr("En las visitas guiadas. Sin valor, nadie pregunta por ella.")),
        c("respuesta", tr("La respuesta buena"), grupo=_G_GUIA),
        c("pista", tr("Pista del tesoro del Tuerto"), grupo=_G_DATOS, ayuda=tr("Con las de todas las piezas que la tienen, en la Cala del Tuerto sale el sextante.")),
        c("sonido", tr("Sonido al escucharla"), "ref", ref="sonido", grupo=_G_DATOS),
        c("decision", tr("Solo si en la historia se decidió"), grupo=_G_DATOS, ayuda=tr("La clave de la decisión, un igual y el número de la opción: tesoro=2.")),
        c("delicada", tr("Pieza delicada"), "si_no", grupo=_G_DATOS)]},
    "grupo_museo": {"titulo": tr("Grupo de visitantes"), "resumen": lambda d: str(d.get("nombre", "?")), "campos": [
        c("id", tr("Identificador"), req=True), c("nombre", tr("Quiénes son, con su artículo"), req=True),
        c("llega", tr("Cómo llegan"), "largo"), c("publico", tr("Qué público es"), "opcion", ops=PUBLICOS, defecto="vecinos"),
        c("n_min", tr("Cuántos vienen, como poco"), "entero", minimo=1, maximo=200, defecto=8), c("n_max", tr("Y como mucho"), "entero", minimo=1, maximo=200, defecto=20),
        c("propina", tr("Propina máxima por persona, en euros"), "decimal", minimo=0, maximo=100),
        c("exigencia", tr("Cuánto preguntan, de 0 a 100"), "decimal", minimo=0, maximo=100, defecto=50),
        c("corrige", tr("Lo que dicen si contestas mal"), ayuda=tr("Huecos: {respuesta}, la buena."))]},
    "exposicion_museo": {"titulo": tr("Exposición temporal"), "resumen": lambda d: str(d.get("titulo", "?")), "campos": [
        c("id", tr("Identificador"), req=True), c("museo", tr("Museo"), "ref", ref="museo", req=True), c("titulo", tr("Título"), req=True),
        c("desc", tr("De qué va"), "largo"), c("piezas", tr("Piezas que encajan"), "refs", ref="pieza_museo"),
        c("publico", tr("Público al que más gusta"), "opcion", ops=PUBLICOS, defecto="vecinos"),
        c("fondo", tr("También encaja lo donado por los buceadores"), "si_no")]},
    "hallazgo_museo": {"titulo": tr("Lo que el museo compra"), "resumen": lambda d: tr('{get}: {get2} euros').format(get=d.get("objeto", "?"), get2=d.get("compra", 0)), "campos": [
        c("id", tr("Identificador"), req=True), c("objeto", tr("Objeto de valor"), "ref", ref="objeto_valor", req=True),
        c("sala", tr("Sala donde se expone"), "ref", ref="sala_museo", req=True),
        c("compra", tr("Lo que paga el museo"), "entero", minimo=0, maximo=1000000),
        c("prestigio", tr("Prestigio si lo donas"), "decimal", minimo=0, maximo=100, defecto=3),
        c("cartela", tr("Su cartela en la audioguía"), "largo")]},
    "recuerdo_padre": {"titulo": tr("Recuerdo del padre"), "resumen": lambda d: str(d.get("titulo", "?")), "campos": [
        c("id", tr("Identificador"), req=True), c("titulo", tr("Título"), req=True),
        c("requiere", tr("Misiones que hay que haber completado"), "refs", tr("Sin marcar ninguna, lo tienes desde el principio."), ref="mision"),
        c("lineas", tr("Frases"), "lista", tr("Se leen por el lector, una a una, como una escena de la historia."), sub="linea", como_pares=("quien", "texto"), req=True),
        c("voz", tr("Voz grabada: nombre base de los archivos"), ayuda=tr("Opcional. Con cem_taxi, la primera frase suena con cem_taxi_1.ogg, la segunda con cem_taxi_2.ogg..., en cualquier carpeta de data/voces del idioma del juego. Sin archivos, la lee el lector."))]},
    "cementerio": {"titulo": tr("Cementerio"), "resumen": lambda d: str(d.get("lugar", "?")), "campos": [
        c("id", tr("Identificador"), req=True),
        c("lugar", tr("Lugar del mapa"), "ref", tr("El lugar que ya está en el mapa. Al entrar, abre el cementerio con la tumba del padre."), ref="lugar", req=True)]},
}
SECCIONES = [("vida_museos", tr("Los museos: números y frases"), "ajuste_museo"), ("cementerio", tr("El cementerio: números y frases"), "ajuste_cementerio"),
             ("museos", tr("Museos"), "museo"), ("salas_museo", tr("Salas de los museos"), "sala_museo"), ("piezas_museo", tr("Piezas de los museos"), "pieza_museo"),
             ("grupos_museo", tr("Grupos de visitantes"), "grupo_museo"), ("exposiciones_museo", tr("Exposiciones temporales"), "exposicion_museo"),
             ("hallazgos_museo", tr("Lo que el museo compra"), "hallazgo_museo"), ("recuerdos_padre", tr("Recuerdos del padre"), "recuerdo_padre"),
             ("cementerios", tr("Cementerios"), "cementerio")]
CAMPO_SIN_SERVIDOR = c("sin_servidor", tr("Solo sin conexión"), "si_no", tr("Con sí, solo se puede firmar sin conexión o en un servidor en línea de la versión 1.8.1 o posterior, como el de los museos."))


def aplicar(esquemas, secciones):
    esquemas.update(ESQUEMAS)
    pos = next((k for k, x in enumerate(secciones) if x[0] == "congregaciones"), len(secciones) - 1) + 1
    secciones[pos:pos] = SECCIONES
    if "empleo_fijo" in esquemas and not any(cp["k"] == "sin_servidor" for cp in esquemas["empleo_fijo"]["campos"]):
        campos = esquemas["empleo_fijo"]["campos"]
        k = next((i for i, cp in enumerate(campos) if cp["k"] == "confianza"), len(campos) - 1) + 1
        campos.insert(k, CAMPO_SIN_SERVIDOR)
