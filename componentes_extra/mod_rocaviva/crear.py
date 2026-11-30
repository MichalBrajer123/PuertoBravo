"""Escribe la expansión «Rocaviva: Deudas de Sangre» y la comprueba con el mismo revisor del editor.

    .venv\\Scripts\\python.exe componentes_extra\\mod_rocaviva\\crear.py

Rocaviva viene de serie desde la 1.8.1 (data\\mods\\rocaviva.json, que es lo que escribe este programa) y además se
publica como componente aparte (componentes_extra\\mod_rocaviva), con sus voces y sus traducciones, para quien la quiera
en una versión anterior o la haya borrado.

Rocaviva es una ciudad de sierra, inventada: una vieja ciudad minera e industrial al norte de Puerto Bravo, entre la
Sierra Negra y el embalse de Peñanegra, con un puerto fluvial en el río Cárcavo por el que bajaban las barcazas de
mineral hasta el mar. Tiene ocho barrios (el Barrio del Horno, el Polígono de la Escoria, el Puerto Fluvial, el Mercado,
el Casco Viejo, La Solana, Las Canteras y El Embalse), tres bandas propias con sus territorios (Los Canteros, Los del
Horno y Los Ribereños), una historia larga de treinta y cinco misiones con tres bandos, traiciones y cinco finales, y
todo lo que se puede usar en Puerto Bravo: tiendas, bares, hospital, comisaría, taller, gasolinera, banco, casas,
negocios, trabajos, iglesia, tren, autobús, aeródromo, barco, pesca, carreras y búsqueda de tesoros.

Solo se juega sin conexión (info.sin_conexion): en un servidor no se puede ir y la huella del mundo no cambia.
Sale con código 1 si el revisor encuentra errores; los avisos se escriben, pero no cuentan como fallo.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))

import crear_mods_ejemplo as CME          # noqa: E402  (las tablas del juego y las ayudas de los mods de ejemplo)

ARMAS, VEHICULOS = CME.ARMAS, CME.VEHICULOS
clon, D = CME.clon, CME.D

ARCHIVO = os.path.join(RAIZ, "data", "mods", "rocaviva.json")
MAPA = "rocaviva"

# Las bandas de Rocaviva, por su nombre: así las nombran los barrios y las decisiones
CANTEROS, HORNO, RIBERENOS = "Los Canteros", "Los del Horno", "Los Ribereños"


def _dec(clave, pregunta, *opciones):
    return {"tipo": "decision", "clave": clave, "pregunta": pregunta,
            "opciones": [dict(zip(("texto", "ayuda", "dice"), o[:3]), **o[3]) for o in opciones]}


def si(paso, clave, opcion):
    """Este paso solo se juega si en la decisión «clave» se eligió esa opción."""
    return dict(paso, si_clave=clave, si_opcion=opcion)


def ir(lugar, texto, **kw):
    return dict({"tipo": "ir", "lugar": lugar, "texto": texto}, **kw)


def L(i, j, lado, pos=36):
    return {"bloque": [i, j], "lado": lado, "pos": pos}


def P(i, j, x, y):
    return {"bloque": [i, j], "xy": [x, y]}


def lugar(ident, nombre, tipo, donde, desc, **kw):
    d = {"id": ident, "nombre": nombre, "tipo": tipo}
    d.update(donde)
    d["desc"] = desc
    d.update(kw)
    return d


# ======================================================================================== la ciudad
def mapa():
    return {
        "id": MAPA, "tipo": "ciudad", "nombre": "Rocaviva", "trafico": 6, "peatones": 6, "nombre_objeto": "Chapa de lámpara de minero",
        "avenidas": ["Avenida de la Fundición", "Avenida de los Mineros", "Avenida del Mazo", "Avenida del Mercado", "Avenida de la Estación",
                     "Avenida de Peñanegra", "Avenida de la Naviera", "Avenida de La Solana", "Avenida del Cárcavo", "Camino de la Presa"],
        "calles": ["Calle de la Escoria", "Calle del Crisol", "Calle de las Barcazas", "Calle de la Plaza Mayor", "Calle del Cabrero",
                   "Calle de los Castaños", "Calle de la Pizarra", "Camino de las Canteras", "Carretera del Embalse"],
        "barrios": [
            {"id": "rv_horno", "nombre": "Barrio del Horno", "i": [0, 2], "j": [0, 2], "ambiente": "amb_rv_fundicion", "banda": HORNO,
             "vehiculos": ["utilitario", "rv_furgon", "furgoneta", "moto", "bici"],
             "descripcion": "Barrio del Horno: bloques de ladrillo de la colonia obrera a la sombra de los Altos Hornos, cerrados desde hace veinticinco años. "
                            "Las chimeneas ya no echan humo, pero el barrio sigue oliendo a hierro. Aquí mandan Los del Horno, los hijos de los que perdieron el trabajo.",
             "descripcion_conquistado": "Barrio del Horno: bloques de ladrillo de la colonia obrera a la sombra de los Altos Hornos, cerrados desde hace veinticinco años. "
                                        "Las chimeneas ya no echan humo, pero el barrio sigue oliendo a hierro. Antes mandaban aquí Los del Horno."},
            {"id": "rv_escoria", "nombre": "Polígono de la Escoria", "i": [3, 5], "j": [0, 1], "ambiente": "amb_industrial", "banda": HORNO,
             "vehiculos": ["camion", "rv_volquete", "furgoneta", "pickup"],
             "descripcion": "Polígono de la Escoria: naves, montañas de escoria negra del viejo horno, un desguace y talleres. Los camiones de áridos no paran en todo el día.",
             "descripcion_conquistado": "Polígono de la Escoria: naves, montañas de escoria negra del viejo horno, un desguace y talleres. Los camiones de áridos no paran en todo el día."},
            {"id": "rv_puerto", "nombre": "Puerto Fluvial", "i": [6, 8], "j": [0, 2], "ambiente": "amb_puerto", "banda": RIBERENOS,
             "vehiculos": ["pickup", "camion", "rv_berlina", "furgoneta"],
             "descripcion": "Puerto Fluvial: muelles de piedra en el río Cárcavo, grúas de las barcazas del mineral y las oficinas de la Naviera Ortigosa. "
                            "Los Ribereños, los hombres de la Naviera, cobran peaje a todo lo que flota.",
             "descripcion_conquistado": "Puerto Fluvial: muelles de piedra en el río Cárcavo, grúas de las barcazas del mineral y las oficinas de la Naviera Ortigosa. "
                                        "Los Ribereños ya no cobran peaje aquí."},
            {"id": "rv_mercado", "nombre": "El Mercado", "i": [3, 5], "j": [2, 5], "ambiente": "amb_rv_mercado",
             "vehiculos": ["utilitario", "taxi", "autobus", "sedan", "furgoneta", "scooter"],
             "descripcion": "El Mercado: el mercado de abastos de hierro y cristal, la estación, la radio, el banco y el hospital. Es el centro de Rocaviva y no es de nadie."},
            {"id": "rv_casco", "nombre": "Casco Viejo", "i": [0, 2], "j": [3, 5], "ambiente": "amb_ciudad", "banda": CANTEROS,
             "vehiculos": ["utilitario", "sedan", "moto", "rv_moto_monte"],
             "descripcion": "Casco Viejo: calles empinadas de piedra negra, la Plaza Mayor, la colegiata y la Taberna El Mazo. Es tierra de Los Canteros desde que hay canteras.",
             "descripcion_conquistado": "Casco Viejo: calles empinadas de piedra negra, la Plaza Mayor, la colegiata y la Taberna El Mazo. Hubo un tiempo en que esto era de Los Canteros."},
            {"id": "rv_solana", "nombre": "La Solana", "i": [6, 8], "j": [3, 5], "ambiente": "amb_residencial",
             "vehiculos": ["lujo", "deportivo", "todoterreno", "rv_berlina", "descapotable"],
             "descripcion": "La Solana: chalés con vistas al embalse, setos recortados y la Villa Ortigosa en lo alto. Aquí viven los que nunca bajaron a una mina."},
            {"id": "rv_canteras", "nombre": "Las Canteras", "i": [0, 2], "j": [6, 7], "ambiente": "amb_rv_cantera", "banda": CANTEROS,
             "vehiculos": ["rv_volquete", "pickup", "rv_moto_monte", "todoterreno"],
             "descripcion": "Las Canteras: los cortes de mármol negro de San Fausto, abiertos en la ladera como escalones de gigante, y la bocamina tapiada de la Garganta. "
                            "El viento silba entre las piedras.",
             "descripcion_conquistado": "Las Canteras: los cortes de mármol negro de San Fausto, abiertos en la ladera como escalones de gigante, y la bocamina tapiada de la Garganta. "
                                        "Los Canteros ya no vigilan los caminos."},
            {"id": "rv_embalse", "nombre": "El Embalse", "i": [3, 8], "j": [6, 7], "ambiente": "amb_rv_embalse",
             "vehiculos": ["todoterreno", "pickup", "bici", "caravana"],
             "descripcion": "El Embalse: el agua verde y quieta de Peñanegra, la presa de hormigón al fondo y, cuando baja el nivel, la torre de la iglesia de Santa Olvido, "
                            "el pueblo que se tragó el pantano."},
        ],
        "bloques": {"1,4": "plaza", "4,3": "plaza", "6,2": "hierba", "7,4": "hierba", "0,7": "arena", "1,7": "arena", "2,7": "arena",
                    "4,7": "hierba", "5,7": "arena", "6,7": "hierba", "8,7": "plaza", "7,0": "muelle", "8,0": "muelle"},
        "casetes": [[40, 60], [150, 290], [260, 120], [330, 470], [420, 230], [500, 520], [560, 90], [610, 360], [90, 430], [220, 540]],
        "lugares": lugares_ciudad(),
    }


def lugares_ciudad():
    return [
        # ---------------------------------------------------------------- Barrio del Horno
        lugar("rv_fundicion", "Altos Hornos de Rocaviva", "monumento", L(1, 1, "S"),
              "Tres chimeneas de ladrillo y una nave inmensa con el techo hundido. Cerraron hace veinticinco años y la Naviera Ortigosa lleva desde entonces vendiéndola a trozos como chatarra.",
              sonido="amb_rv_fundicion"),
        lugar("rv_casa_pueblo", "Casa del Pueblo del Horno", "monumento", L(0, 1, "S"),
              "El viejo local del sindicato: carteles de huelgas antiguas, una cafetera que no se apaga y un salón de actos donde se decide todo a mano alzada. Aquí está Severino Lasa.",
              sonido="lugar_bar"),
        lugar("rv_taberna_colada", "Taberna La Colada", "taberna", L(1, 0, "N"),
              "Mesas de formica, dados en un cubilete de cuero y un tablón con encargos. Aquí beben los del turno que ya no existe."),
        lugar("rv_casa_obrera", "Piso de la Colonia Obrera", "casa", L(0, 0, "E"),
              "Un tercero sin ascensor en la colonia del Horno, con balcón a las chimeneas y una plaza en la cochera comunitaria.", precio=6200, garaje=1),
        lugar("rv_gimnasio", "Gimnasio El Yunque", "gimnasio", L(2, 0, "S"),
              "Sacos de boxeo colgados de cadenas de la fundición y un cuadrilátero de tablones."),
        lugar("rv_comedor", "Comedor de la Casa del Pueblo", "ong", L(2, 1, "O"),
              "Los jubilados del Horno cocinan para quien no llega a fin de mes. Siempre hacen falta manos."),
        lugar("rv_farmacia", "Farmacia de la Colonia", "farmacia", L(2, 2, "S"),
              "Botiquines, jarabes y una farmacéutica que conoce a todo el barrio por la receta."),
        lugar("rv_empenos", "Compro Oro El Crisol", "empenos", L(0, 2, "E"),
              "Casa de empeños. Relojes de jubilación, alianzas y alguna lámpara de minero."),
        # ---------------------------------------------------------------- Polígono de la Escoria
        lugar("rv_desguace", "Desguace La Escoria", "desguace", L(3, 0, "S"),
              "Coches aplastados en torres y un imán que suena como un trueno. Pagan por cualquier vehículo, y no preguntan."),
        lugar("rv_taller", "Talleres Peñasco", "taller", L(4, 0, "N"),
              "Un taller grande del polígono: coches, camiones de áridos y volquetes de cantera. Lo lleva Fermina Peñasco con su sobrino."),
        lugar("rv_proveedor", "Nave Siete de la Escoria", "proveedor", L(5, 0, "E"),
              "Una nave sin rótulo detrás de la escoria. Dentro se vende lo que no se vende fuera.", adultos=True,
              factor={"hierba": 1.0, "polvo": 1.1, "pastillas": 0.95, "cristal": 1.15}),
        lugar("rv_aridos", "Áridos y Hormigones Rocaviva", "negocio", L(3, 1, "S"),
              "Una planta de hormigón con dos silos y una báscula. Está en venta desde que la Naviera se quedó sin contratos. Da dinero cada medianoche.",
              sonido="lugar_taller", precio=30000, ingresos=650, requiere="rv08", vehiculo="rv_volquete"),
        lugar("rv_gasolinera", "Gasolinera de la Escoria", "tienda", L(5, 1, "S"),
              "Cuatro surtidores, una tienda pequeña y café de máquina para los camioneros.", surtidor=True),
        lugar("rv_circuito", "Salida del circuito de la Escoria", "carrera", L(4, 1, "S"),
              "Rectas entre naves y curvas entre montañas de escoria. Se corre de noche."),
        lugar("rv_salida", "Salida sur, carretera de Puerto Bravo", "salida", L(5, 0, "S", 52),
              "La carretera de la sierra, que baja entre pinares y túneles hasta Puerto Bravo.", sonido="lugar_salida",
              a_mapa="puerto_bravo", a_lugar="pb_salida_rocaviva", km=48, horas=1.0),
        # ---------------------------------------------------------------- Puerto Fluvial
        lugar("rv_embarcadero", "Embarcadero del Puerto Fluvial", "embarcadero", L(7, 0, "S"),
              "Un muelle de piedra sobre el Cárcavo. Río abajo, tras las esclusas, se sale al mar.", a_mapa="mar", a_lugar="mar_rocaviva", agua="rio"),
        lugar("rv_nautica", "Náutica del Cárcavo", "nautica", L(7, 0, "E"),
              "Barcazas, lanchas y alguna barca de remos. Las dejan amarradas en el embarcadero.", embarcadero="rv_embarcadero"),
        lugar("rv_lonja", "Lonja fluvial de Rocaviva", "pescaderia", L(6, 0, "N"),
              "Aquí compran las truchas del Cárcavo y los lucios del embalse, al peso y en efectivo."),
        lugar("rv_muelle_carga", "Muelle de carga del mineral", "monumento", P(8, 0, 40, 20),
              "Tolvas oxidadas, una grúa de pórtico y la caseta donde Los Ribereños cobran el peaje del río.", sonido="lugar_embarcadero"),
        lugar("rv_naviera", "Oficinas de la Naviera Ortigosa", "monumento", L(8, 1, "S"),
              "Un edificio de piedra con un ancla de bronce en la puerta. Desde aquí los Ortigosa llevan el río, la presa y media ciudad.",
              sonido="lugar_banco"),
        lugar("rv_remolcador", "Casa de Comidas El Remolcador", "comida", L(6, 1, "S"),
              "Menú de barquero: guiso, pan y vino de la ribera. Aquí desayuna Paco Requena."),
        lugar("rv_orilla", "Orilla del Cárcavo", "pesca", P(6, 2, 20, 40),
              "Un recodo del río con sauces. Pican las truchas a primera hora.", sonido="lugar_rio", agua="rio"),
        lugar("rv_pension", "Pensión La Esclusa", "hotel", L(7, 2, "S"),
              "Ocho habitaciones sobre el río y un ventilador en cada una.", precio_noche=35),
        lugar("rv_concesionario", "Automóviles Sierra Negra", "concesionario", L(8, 2, "O"),
              "Volquetes, motos de monte, berlinas y todoterrenos para la sierra.",
              modelos=["rv_volquete", "rv_moto_monte", "rv_berlina", "rv_furgon", "todoterreno", "pickup"]),
        # ---------------------------------------------------------------- El Mercado
        lugar("rv_mercado_abastos", "Mercado de Abastos de Rocaviva", "tienda", L(4, 2, "S"),
              "Un mercado de hierro y cristal: puestos de embutido, quesos de la sierra, fruta y una churrería en la esquina.", surtido="mercado"),
        lugar("rv_estacion", "Estación de autobuses de Rocaviva", "estacion", L(3, 2, "S"),
              "Cuatro dársenas y un bar. Los autobuses bajan a Puerto Bravo por la carretera de la sierra.", precio=30),
        lugar("rv_tren", "Estación de tren de Rocaviva", "tren", L(5, 2, "N", 45),
              "Una estación de piedra con reloj y un andén largo, de cuando bajaba el mineral en tren. De aquí salen los trenes a las demás localidades a las que se llega por tierra."),
        lugar("rv_radio", "Radio Rocaviva", "periodico", L(3, 3, "E"),
              "Una emisora local en un entresuelo: dos micrófonos, un tocadiscos y Nieves Olano, que lo cuenta todo."),
        lugar("rv_banco", "Caja de la Sierra", "banco", L(5, 3, "S"),
              "Mármol negro de las canteras en el suelo y una ventanilla con reja."),
        lugar("rv_plaza_mercado", "Plaza del Mercado", "monumento", P(4, 3, 36, 36),
              "Una plaza con soportales y una fuente de hierro fundido en los Altos Hornos, del año de la inauguración.", fuente=True, sonido="lugar_fuente"),
        lugar("rv_loteria", "Lotería El Filón", "loteria", L(3, 4, "S"),
              "Dicen que aquí cayó el gordo el año que cerró la mina."),
        lugar("rv_empleo", "Oficina de empleo de Rocaviva", "empleo", L(3, 4, "E"),
              "Ofertas de jornadas, oficios y ascensos. Media ciudad ha pasado por aquí."),
        lugar("rv_pizzeria", "Pizzería La Cantera", "pizzeria", L(4, 4, "S"),
              "Horno de leña y reparto en moto por las cuestas. Buscan repartidor."),
        lugar("rv_hospital", "Hospital Comarcal de Rocaviva", "hospital", L(5, 4, "S"),
              "El hospital de la comarca. Urgencias, a la vuelta."),
        lugar("rv_taxi", "Parada de taxis del Mercado", "taxi", L(5, 3, "E"),
              "Taxis negros con una franja verde.", vehiculo="taxi"),
        lugar("rv_ropa", "Confecciones La Mina", "ropa", L(4, 2, "E"),
              "Ropa de trabajo, botas de monte y algún traje para las bodas."),
        # ---------------------------------------------------------------- Casco Viejo
        lugar("rv_taberna_mazo", "Taberna El Mazo", "taberna", L(0, 3, "S"),
              "Una taberna de piedra con un mazo de cantero colgado sobre la barra. Dados, vino de pitarra y encargos. En la mesa del fondo se sienta Brígida Cantero."),
        lugar("rv_plaza_mayor", "Plaza Mayor de Rocaviva", "monumento", P(1, 4, 36, 36),
              "Una plaza porticada de piedra negra con una fuente de cuatro caños. Los domingos hay mercadillo.", fuente=True, sonido="lugar_fuente"),
        lugar("rv_iglesia", "Colegiata de la Virgen de la Roca", "monumento", L(2, 4, "S"),
              "Una iglesia románica con la Virgen de la Roca, patrona de los canteros, y una lápida con once nombres junto a la puerta.", sonido="lugar_iglesia"),
        lugar("rv_comisaria", "Comisaría de Rocaviva", "comisaria", L(2, 3, "S"),
              "La comisaría de la ciudad, en un caserón con escudo. Aquí manda la inspectora Amparo Duarte."),
        lugar("rv_ayuntamiento", "Ayuntamiento de Rocaviva", "monumento", L(1, 3, "N"),
              "Un edificio con torre de reloj. En el salón de plenos hay un cuadro de don Aurelio Ortigosa inaugurando la presa.", sonido="lugar_iglesia"),
        lugar("rv_armeria", "Armería La Sierra", "armeria", L(0, 4, "E"),
              "Escopetas de monte, cartuchos y cuchillos de caza. Al fondo, lo que no se enseña."),
        lugar("rv_casa_casco", "Casa de piedra de la calle del Mazo", "casa", L(0, 5, "S"),
              "Dos plantas de piedra, vigas de castaño y una cochera en lo que fue la cuadra.", precio=18000, garaje=1),
        lugar("rv_meson", "Mesón El Cabrero", "comida", L(2, 5, "S"),
              "Migas, caldereta y queso de la sierra. Las mesas son de pizarra."),
        lugar("rv_academia", "Escuela de Oficios de la Sierra", "academia", L(1, 5, "S"),
              "Cursos de conducción, puntería, resistencia y pesca, en las aulas de la antigua escuela de minas."),
        lugar("rv_cine", "Cine Avenida", "cine", L(2, 3, "E"),
              "Un cine de los de antes, con palco y cortinas rojas."),
        # ---------------------------------------------------------------- La Solana
        lugar("rv_villa", "Villa Ortigosa", "monumento", L(8, 5, "S"),
              "Una casona de indianos con torre, jardín en terrazas y la mejor vista del embalse. Aquí vive don Aurelio Ortigosa con sus hijos.",
              sonido="lugar_fuente"),
        lugar("rv_chale", "Chalé de La Solana", "casa", L(7, 5, "S"),
              "Un chalé con piscina, porche de madera y garaje para tres coches, con el embalse a los pies.", precio=96000, garaje=3),
        lugar("rv_atico", "Ático del Paseo del Cárcavo", "casa", L(6, 3, "S"),
              "Un ático luminoso con terraza sobre el río y dos plazas de garaje.", precio=42000, garaje=2),
        lugar("rv_mirador", "Restaurante El Mirador del Embalse", "comida", L(7, 3, "N"),
              "Mantel de hilo, cordero asado y una cristalera sobre el agua.", caro=True),
        lugar("rv_casino", "Casino del Embalse", "casino", L(6, 4, "S"),
              "Ruleta, cartas y tragaperras en el antiguo balneario."),
        lugar("rv_club", "Sala Pizarra", "club", L(8, 3, "S"),
              "Luz baja, música lenta y copas caras. Nadie pregunta de dónde viene el dinero.", adultos=True),
        lugar("rv_parque", "Parque de La Solana", "monumento", P(7, 4, 36, 36),
              "Castaños centenarios, un estanque con patos y bancos de hierro.", sonido="amb_parque", fuente=True),
        lugar("rv_notaria", "Notaría Carvajal", "monumento", L(6, 5, "S"),
              "Una notaría con placa de latón. Aquí se firman las herencias de La Solana.", sonido="lugar_banco"),
        lugar("rv_recreativos", "Recreativos El Lingote", "feria", L(8, 4, "O"),
              "Máquinas recreativas, futbolines y un tiro al blanco."),
        # ---------------------------------------------------------------- Las Canteras
        lugar("rv_cantera", "Cantera de San Fausto", "monumento", P(1, 7, 36, 30),
              "Un corte de mármol negro de cuarenta metros. Abajo, bloques a medio sacar y una grúa de cable parada.", sonido="amb_rv_cantera"),
        lugar("rv_mina", "Bocamina de la Garganta", "monumento", P(0, 7, 30, 40),
              "La entrada tapiada de la mina de la Garganta, inundada en 1987. Alguien ha dejado flores secas en la reja.", sonido="viento_playa"),
        lugar("rv_polvorin", "Polvorín de la cantera", "monumento", L(2, 6, "S"),
              "Una caseta de hormigón con puerta de hierro y un cartel de peligro medio borrado."),
        lugar("rv_escombrera", "Escombrera de San Fausto", "tesoro", P(2, 7, 40, 30),
              "Montañas de recortes de mármol. Entre las piedras sale de todo: herramientas, monedas y alguna chapa de minero."),
        lugar("rv_casa_cantero", "Casa del cantero", "casa", L(0, 6, "E"),
              "Una casa de piedra junto al camino de las canteras, con huerto y una cochera.", precio=3600, garaje=1),
        lugar("rv_protectora", "Protectora El Mastín", "protectora", L(1, 6, "S"),
              "Mastines de la sierra y perros de las canteras abandonadas. Aquí puedes adoptar uno."),
        # ---------------------------------------------------------------- El Embalse
        lugar("rv_presa", "Presa de Peñanegra", "monumento", P(8, 7, 40, 40),
              "Un muro de hormigón de sesenta metros con el aliviadero rugiendo. En la galería de dentro hay grietas que nadie quiere ver.", sonido="lugar_rv_presa"),
        lugar("rv_casa_guarda", "Casa del guarda de la presa", "monumento", L(7, 6, "S"),
              "Una casita encalada al pie de la presa, con un barómetro en la puerta. Aquí vive Telmo Arrieta, el guarda.", sonido="lugar_casa"),
        lugar("rv_santa_olvido", "Orilla de Santa Olvido", "monumento", P(5, 7, 36, 50),
              "Desde aquí, cuando baja el agua, asoma la torre de la iglesia del pueblo que se tragó el embalse. Dicen que a veces suena la campana.", sonido="amb_rv_embalse"),
        lugar("rv_pesquera", "Pesquera del embalse", "pesca", P(4, 7, 30, 40),
              "Un embarcadero de tablones sobre el agua verde. Pican lucios y carpas.", sonido="amb_rv_embalse", agua="lago"),
        lugar("rv_aerodromo", "Aeródromo de la sierra", "aeropuerto", L(3, 6, "S"),
              "Una pista asfaltada junto al embalse, de los hidroaviones contra incendios. Llegan avionetas de línea y se alquilan avionetas.", aerodromo=True, precio=120),
        lugar("rv_carrera_presa", "Salida de la carrera de la presa", "carrera", L(6, 6, "S"),
              "Se sube por la carretera del embalse hasta la presa y se vuelve. Gana quien no acaba en el agua."),
        lugar("rv_merendero", "Merendero del embalse", "comida", L(6, 6, "N", 20),
              "Mesas de madera bajo los pinos, bocadillos y limonada."),
        lugar("rv_barcas", "Alquiler de barcas de Peñanegra", "negocio", L(5, 6, "S"),
              "Doce barcas de remo y un patín con forma de cisne. En verano no paran. Da dinero cada medianoche.",
              sonido="lugar_rio", precio=22000, ingresos=420, requiere="rv11"),
    ]


def lugares_fuera():
    """Lo que el mod pone fuera de Rocaviva: la salida desde Puerto Bravo y la desembocadura del Cárcavo en el mar."""
    return [
        {"id": "pb_salida_rocaviva", "mapa": "puerto_bravo", "nombre": "Salida noroeste, carretera de la sierra de Rocaviva", "tipo": "salida", "bloque": [0, 7], "lado": "O", "pos": 36,
         "sonido": "lugar_salida", "a_mapa": MAPA, "a_lugar": "rv_salida", "km": 48, "horas": 1.0,
         "desc": "La carretera de la sierra, que sube entre pinares y túneles hasta Rocaviva."},
        {"id": "mar_rocaviva", "mapa": "mar", "nombre": "Desembocadura del Cárcavo, desde el mar", "tipo": "muelle", "xy": [120, 1380], "sonido": "lugar_boya",
         "a_mapa": MAPA, "a_lugar": "rv_embarcadero",
         "desc": "La boca del río Cárcavo, al oeste de Puerto Bravo. Río arriba, tras las esclusas, está el puerto fluvial de Rocaviva."},
    ]


# ======================================================================================== la historia
# Quién habla: Encarna (la de Puerto Bravo), Paco Requena (el barquero), la inspectora Amparo Duarte, Nieves Olano (Radio
# Rocaviva), Brígida y Rufino Cantero, Severino Lasa y Carmela Ruiz (Los del Horno), Valentina, Íñigo y don Aurelio
# Ortigosa, Telmo Arrieta (el guarda de la presa), Octavio Salcedo (el comprador de Puerto Bravo) y el abogado Montalvo.
def misiones():
    m = []
    # ------------------------------------------------------------------------------------ prólogo y llegada
    m.append({"id": "rv01", "titulo": "El barquero de la sierra", "capitulo": 62, "contacto": "Encarna", "lugar": "bar_gaviota", "requiere": ["m01"],
              "resumen": "En el Bar La Gaviota, Encarna te presenta a un barquero de Rocaviva que necesita llevar una furgoneta a casa esta misma noche.",
              "pasos": [
                  D(("Encarna", "Siéntate, que te presento a alguien. Este es Paco Requena, barquero del Cárcavo. Nos conocemos de cuando yo servía mesas en la sierra."),
                    ("Paco", "Encantado. Tengo una furgoneta con piezas de motor para mi barcaza, aparcada aquí delante. Si no está mañana en Rocaviva, pierdo el contrato del verano."),
                    ("Paco", "Mi sobrino iba a llevarla, pero anoche le dieron una paliza en el puerto. Dos tipos con acento de la sierra. Le dijeron que yo debo dinero, y no debo nada."),
                    ("Encarna", "Paco es de fiar. Llévasela, que yo te respondo. Y ten cuidado en la carretera, que esto huele raro.")),
                  {"tipo": "robar", "lugar": "bar_gaviota", "modelo": "furgoneta", "nombre": "la furgoneta de Paco", "abierto": True,
                   "texto": "Sube a la furgoneta de Paco, aparcada junto al Bar La Gaviota. Está abierta."},
                  {"tipo": "entregar", "lugar": "rv_remolcador", "salud_min": 50,
                   "texto": "Lleva la furgoneta a Rocaviva, a la Casa de Comidas El Remolcador, en el Puerto Fluvial. Sal por la carretera de la sierra, al noroeste de Puerto Bravo, y no la destroces."},
                  D(("Narrador", "Rocaviva te recibe con olor a hierro y a pino. Al fondo del valle brilla el embalse, y encima, la presa, gris como una lápida."),
                    ("Paco", "Has llegado entera la furgoneta, que no es poco con esas curvas. Bienvenid[o|a] a Rocaviva."),
                    ("Paco", "Te voy a decir una cosa: aquí todo el mundo le debe algo a alguien. Y las deudas de esta ciudad no se pagan con dinero."),
                    ("Paco", "Quédate unos días. Mañana tengo una carga para el río y me vendría bien alguien que no tenga miedo a los Ribereños."))],
              "recompensa": {"dinero": 400}})
    m.append({"id": "rv02", "titulo": "Peaje en el río", "capitulo": 62, "contacto": "Paco", "lugar": "rv_remolcador", "requiere": ["rv01"],
              "resumen": "Los Ribereños, los hombres de la Naviera Ortigosa, quieren cobrarle a Paco un peaje que no existe.",
              "pasos": [
                  D(("Paco", "Las piezas ya están en la barcaza. Ahora viene lo difícil: en el muelle de carga hay una caseta donde Los Ribereños cobran por pasar."),
                    ("Paco", "Antes era un euro por tonelada, para el mantenimiento de las esclusas. Ahora es lo que ellos digan, y lo que dicen es que yo debo tres mil."),
                    ("Dani", "¿Y quién manda a los Ribereños?"),
                    ("Paco", "La Naviera Ortigosa. Y a la Naviera, don Aurelio y su hijo Íñigo. Ve al muelle y diles que la barcaza de Requena pasa hoy, con o sin su permiso.")),
                  {"tipo": "eliminar", "lugar": "rv_muelle_carga", "texto": "Ve al muelle de carga del mineral y echa a Los Ribereños de la caseta del peaje.",
                   "enemigos": [{"n": 3, "clase": "rv_riberenyo"}, {"n": 1, "clase": "rv_riberenyo", "tipo": "Cobrador de la Naviera", "intimidar": True, "salud": 80}]},
                  {"tipo": "recoger", "lugar": "rv_muelle_carga", "objeto": "el libro de peajes de la caseta", "texto": "Recoge el libro de peajes que hay en la caseta."},
                  {"tipo": "policia", "nivel": 1, "texto": "Alguien ha llamado a la policía. Despista a la patrulla."},
                  D(("Narrador", "El libro de peajes tiene dos columnas: lo que se cobra y lo que se entrega. Lo que se entrega va a un nombre que se repite en cada página: O. Salcedo, Puerto Bravo."),
                    ("Paco", "Salcedo... Ese no es de aquí. Con esto vas a tener visita, ya lo verás. En Rocaviva nadie le quita nada a la Naviera sin que lo sepa la inspectora."))],
              "recompensa": {"dinero": 600}})
    m.append({"id": "rv03", "titulo": "La inspectora", "capitulo": 62, "contacto": "Duarte", "lugar": "rv_comisaria", "requiere": ["rv02"],
              "resumen": "La inspectora Amparo Duarte quiere hablar con quien ha vaciado la caseta del peaje.",
              "pasos": [
                  D(("Duarte", "Siéntese. Soy la inspectora Amparo Duarte. En tres días ha hecho usted más ruido en Rocaviva que yo en tres años."),
                    ("Duarte", "No la voy a detener. Ese libro de peajes me interesa más que usted. Hay un hombre de Puerto Bravo, Octavio Salcedo, que lleva un mes viniendo los jueves a la Naviera."),
                    ("Duarte", "Hoy es jueves. Vigile las oficinas de la Naviera desde fuera y dígame quién entra y con qué. Sin que la vean, que a mí no me dejan ni acercarme.")),
                  {"tipo": "vigilar", "lugar": "rv_naviera", "segundos": 50, "radio": 25,
                   "resultado": "Un coche de Puerto Bravo para en la puerta. Baja un hombre de traje gris con un maletín. Íñigo Ortigosa sale a recibirle y le acompaña dentro. Al rato salen los dos riéndose, sin el maletín.",
                   "texto": "Vigila las oficinas de la Naviera Ortigosa sin que te vean. Cuando oigas pasos, quédate quiet[o|a] o agáchate con la X."},
                  ir("rv_comisaria", "Vuelve a la comisaría y cuéntaselo a la inspectora Duarte."),
                  D(("Duarte", "Un maletín que entra lleno y sale vacío. Salcedo le está comprando algo a Íñigo, y no son barcazas."),
                    ("Duarte", "Le voy a pedir una cosa más. Vaya a Radio Rocaviva y hable con Nieves Olano. Ella lleva años detrás de los Ortigosa, y a mí no me habla."))],
              "recompensa": {"dinero": 500}})
    m.append({"id": "rv04", "titulo": "Radio Rocaviva", "capitulo": 62, "contacto": "Nieves", "lugar": "rv_radio", "requiere": ["rv03"],
              "resumen": "Nieves Olano, la de la radio, quiere saber adónde va de noche Rufino Cantero.",
              "pasos": [
                  D(("Nieves", "Te manda la inspectora, ¿verdad? Lo sé porque eres [el|la] únic[o|a] que ha entrado aquí este mes sin pedir una canción."),
                    ("Nieves", "Te cuento lo que sabe toda la ciudad y nadie dice. En 1987 se inundó la mina de la Garganta con once mineros dentro. Dijeron que fue un accidente."),
                    ("Nieves", "Culparon al capataz, Ezequiel Cantero. Murió en la cárcel. Su viuda, Brígida, lleva treinta años esperando cobrarse esa deuda."),
                    ("Nieves", "Su hijo Rufino sale cada noche de la Taberna El Mazo y sube a las canteras. Síguele sin que te vea y dime qué hace allí arriba.")),
                  {"tipo": "seguir", "lugar": "rv_taberna_mazo", "destino": "rv_mina", "persona": "Rufino Cantero",
                   "texto": "Ve a la Taberna El Mazo y sigue a Rufino Cantero sin que te descubra. Guíate por sus pasos."},
                  D(("Narrador", "Rufino se detiene ante la reja de la bocamina de la Garganta. Deja unas flores, enciende una lámpara de minero y se queda un rato quieto, hablando en voz baja."),
                    ("Rufino", "Once, padre. Once nombres. Y el día que caiga el último Ortigosa, te saco de esa cárcel aunque sea en el recuerdo.")),
                  ir("rv_radio", "Vuelve a Radio Rocaviva y cuéntaselo a Nieves."),
                  D(("Nieves", "Le habla a su padre. Eso es lo que hace Rufino Cantero: rezar a una reja y afilar el rencor."),
                    ("Nieves", "Ahora ya te conocen las tres familias de esta ciudad, aunque tú no las conozcas a ellas. Prepárate, que te van a llamar todas."))],
              "recompensa": {"dinero": 450}})
    # ------------------------------------------------------------------------------------ las tres familias
    m.append({"id": "rv05", "titulo": "La matriarca", "capitulo": 62, "contacto": "Brígida", "lugar": "rv_taberna_mazo", "requiere": ["rv04"],
              "resumen": "Brígida Cantero, la matriarca de Los Canteros, quiere que bajes a la mina inundada.",
              "pasos": [
                  D(("Brígida", "Mi hijo dice que le seguiste hasta la reja. Si fueras de la Naviera ya estarías en el fondo del embalse. Así que no lo eres."),
                    ("Brígida", "Mi marido no inundó esa mina. La inundaron desde arriba, subiendo el agua de la presa antes de tiempo, para cobrar la concesión."),
                    ("Brígida", "Cada minero llevaba una chapa con su número para la lámpara. Si las once chapas siguen colgadas en el cuarto de lámparas, es que bajaron todos y nadie les avisó."),
                    ("Brígida", "Los Ribereños vigilan la bocamina desde hace un mes. Entra sin que te oigan y tráeme esas chapas.")),
                  {"tipo": "sigilo", "lugar": "rv_mina", "guardias": 3, "objeto": "las once chapas de lámpara",
                   "texto": "Ve a la bocamina de la Garganta y llega al cuarto de lámparas sin que te oigan los vigilantes. Agáchate con la X y no corras."},
                  ir("rv_taberna_mazo", "Vuelve a la Taberna El Mazo con las chapas."),
                  D(("Narrador", "Brígida extiende las once chapas sobre la mesa de pizarra. Están oxidadas, pero los números se leen todos."),
                    ("Brígida", "Once. Bajaron todos. Nadie los avisó. Treinta años diciendo que mi Ezequiel los mandó a morir."),
                    ("Rufino", "Madre, con esto bajamos a la Solana esta misma noche."),
                    ("Brígida", "Con esto no bajamos a ningún sitio, Rufino. Una deuda de sangre se cobra entera o no se cobra.")),
                  {"tipo": "dar", "arma": "rv_pico"}],
              "recompensa": {"dinero": 700}})
    m.append({"id": "rv06", "titulo": "Los del Horno", "capitulo": 62, "contacto": "Severino", "lugar": "rv_casa_pueblo", "requiere": ["rv04"],
              "resumen": "Un camión de la Naviera se lleva de la fundición lo último que queda de valor, y Los del Horno quieren pararlo.",
              "pasos": [
                  D(("Severino", "Así que eres quien tiene a media ciudad hablando. Soy Severino Lasa. Fui fundidor treinta años, hasta que los Ortigosa cerraron el horno."),
                    ("Carmela", "Y yo Carmela Ruiz. Él habla y yo hago. Ahora mismo sale un camión de la Naviera con la colada de bronce de la fundición, la que guardábamos para el día que volviéramos a abrir."),
                    ("Severino", "Es lo último que queda. Si se lo llevan, el horno ya no es más que ladrillo. Párales antes de que lleguen al río.")),
                  {"tipo": "perseguir", "lugar": "rv_fundicion", "modelo": "camion", "nombre": "el camión de la Naviera", "salud": 260, "limite": 300,
                   "texto": "Alcanza y destroza el camión de la Naviera antes de cinco minutos, antes de que llegue al Puerto Fluvial."},
                  {"tipo": "recoger", "aqui": True, "objeto": "el lingote de bronce con el sello del Horno", "texto": "Recoge el lingote de bronce que ha caído del camión."},
                  ir("rv_casa_pueblo", "Vuelve a la Casa del Pueblo con el lingote."),
                  D(("Carmela", "Mira el sello: Altos Hornos de Rocaviva, colada de 1998. Lo hicimos nosotros, el último día."),
                    ("Severino", "Los Ortigosa no solo vendieron la fundición. Vendieron también el agua del embalse a una empresa de Puerto Bravo. Lo sé porque me ofrecieron trabajo de guarda allí."),
                    ("Severino", "Quieren vaciar la sierra y venderla a trozos. Si algún día decides de qué lado estás, aquí hay sitio.")),
                  {"tipo": "dar", "arma": "rv_martillo"}],
              "recompensa": {"dinero": 700}})
    m.append({"id": "rv07", "titulo": "La heredera", "capitulo": 62, "contacto": "Valentina", "lugar": "rv_villa", "requiere": ["rv04"],
              "resumen": "Valentina Ortigosa, la hija de don Aurelio, quiere salir de la villa sin que se entere su hermano.",
              "pasos": [
                  D(("Valentina", "No me mires así. Sé lo que dicen de mi familia, y casi todo es verdad. Soy Valentina Ortigosa."),
                    ("Valentina", "Mi padre está enfermo y mi hermano Íñigo ha cogido las riendas. Está vendiendo el embalse a un tal Salcedo, de Puerto Bravo, y la presa no aguanta una venta así."),
                    ("Valentina", "Tengo una cita en la estación con un abogado que puede pararlo. Mi hermano tiene hombres en la puerta. Acompáñame hasta el tren.")),
                  {"tipo": "escoltar", "lugar": "rv_villa", "destino": "rv_tren", "persona": "Valentina Ortigosa",
                   "texto": "Acompaña a Valentina desde la Villa Ortigosa hasta la estación de tren."},
                  {"tipo": "eliminar", "lugar": "rv_tren", "ya": True, "texto": "Los hombres de Íñigo han seguido a Valentina hasta la estación. Que no se la lleven.",
                   "enemigos": [{"n": 3, "clase": "rv_escolta_naviera"}]},
                  D(("Valentina", "Gracias. Íñigo no me haría daño, creo. Pero no me habría dejado subir al tren."),
                    ("Valentina", "Te diré lo que nadie en esta familia dice: mi abuelo dio la orden de subir el agua en 1987. Mi padre lo sabe. Y mi hermano lo usa para tenerle callado."),
                    ("Valentina", "Si quieres saber cómo de mal está la presa, habla con Telmo Arrieta, el guarda. Es el único que nunca ha cobrado de nosotros."))],
              "recompensa": {"dinero": 800}})
    m.append({"id": "rv08", "titulo": "El guarda de la presa", "capitulo": 63, "contacto": "Telmo", "lugar": "rv_casa_guarda", "requiere": ["rv05", "rv06", "rv07"],
              "resumen": "Telmo Arrieta, el viejo guarda de la presa, ha visto algo en la galería y no se atreve a decirlo en voz alta.",
              "pasos": [
                  D(("Telmo", "Te esperaba. Aquí arriba se oye todo: lo que sube del pueblo y lo que se mueve dentro del muro."),
                    ("Telmo", "La presa tiene grietas desde hace dos inviernos. Lo apunto todo en mi cuaderno, como me enseñó mi padre, que también fue guarda. La Naviera no quiere ni leerlo."),
                    ("Telmo", "Y estas noches entran hombres en la galería del aliviadero con taladros. Esta noche vuelven. Míralo tú, que yo ya no tengo edad para esconderme.")),
                  {"tipo": "vigilar", "lugar": "rv_presa", "segundos": 55, "radio": 25,
                   "resultado": "Cuatro Ribereños bajan a la galería con taladros y cajas. Uno de ellos marca con tiza el muro del aliviadero, junto a la grieta grande. Íñigo Ortigosa espera fuera, en su coche, con las luces apagadas.",
                   "texto": "Vigila la presa de Peñanegra sin que te vean. Cuando oigas pasos, quédate quiet[o|a] o agáchate con la X."},
                  ir("rv_casa_guarda", "Vuelve a la casa del guarda y cuéntaselo a Telmo."),
                  D(("Telmo", "Marcan el aliviadero. Si vuelan la compuerta con el embalse lleno, el agua baja por las canteras y se lleva la mitad del Casco Viejo."),
                    ("Telmo", "Y después dirán que fue la grieta, que fue la naturaleza. Como en 1987. Las deudas de esta ciudad siempre las pagan los mismos."),
                    ("Telmo", "Tú ya has comido en la mesa de las tres familias. Alguna tendrá que pararlo. Piensa bien a quién se lo cuentas primero.")),
                  _dec("rv_bando", "Sabes lo que traman en la presa. Cada familia te ha pedido que estés de su lado. ¿A quién se lo cuentas y con quién te quedas?",
                       ("Con Los Canteros de Brígida", "Las canteras son lo primero que se llevaría el agua. Brígida quiere cobrarse la deuda de 1987, y su manera es la venganza. "
                        "Ganas el respeto de Los Canteros y Los Ribereños irán a por ti.", "Subes al Casco Viejo. Brígida te escucha sin parpadear y después dice una sola palabra: entera.",
                        {"banda": CANTEROS, "banda_puntos": 40}),
                       ("Con Valentina Ortigosa, contra su hermano", "Desde dentro de la Naviera: Valentina quiere quitarle el mando a Íñigo y deshacer la venta. "
                        "Es el camino de los despachos, del dinero y de las traiciones de familia.", "Valentina te abre la puerta de servicio de la villa. Dice que, a partir de hoy, te paga ella.",
                        {"banda": RIBERENOS, "banda_puntos": 20}),
                       ("Con Los del Horno de Severino", "Con los obreros: Severino quiere que la sierra vuelva a ser de los que la trabajan, y la colada de bronce le ha dado una idea. "
                        "Ganas el respeto de Los del Horno y Los Ribereños irán a por ti.", "En la Casa del Pueblo se vota a mano alzada si te aceptan. Se levantan todas las manos.",
                        {"banda": HORNO, "banda_puntos": 40}))],
              "recompensa": {"dinero": 900}})
    m += rama_canteros() + rama_naviera() + rama_horno() + tronco_final() + finales() + encargos()
    return m


# ------------------------------------------------------------------------------------ rama de Los Canteros
def rama_canteros():
    c = {"si_clave": "rv_bando", "si_opcion": 1, "capitulo": 64}
    return [
        dict(c, id="rc1", titulo="Pólvora de cantera", contacto="Brígida", lugar="rv_taberna_mazo", requiere=["rv08"],
             resumen="Brígida quiere sacar del polvorín de la cantera la dinamita vieja antes de que la encuentren los Ribereños.",
             pasos=[
                 D(("Brígida", "Si Íñigo quiere volar la presa, buscará explosivos, y los más cercanos son los nuestros: el polvorín de San Fausto, que está lleno desde que cerramos."),
                   ("Rufino", "Hay un volquete de la cantera al lado del polvorín. Cárgalo y bájalo a la escombrera, que allí lo enterramos donde no lo encuentre nadie."),
                   ("Brígida", "Despacio. Esa dinamita tiene treinta años y suda. Un bache fuerte y no queda de ti ni la chapa.")),
                 {"tipo": "robar", "lugar": "rv_polvorin", "modelo": "rv_volquete", "nombre": "el volquete cargado de dinamita", "abierto": True,
                  "texto": "Sube al volquete que está junto al polvorín de la cantera."},
                 {"tipo": "entregar", "lugar": "rv_escombrera", "salud_min": 75, "limite": 240,
                  "texto": "Lleva el volquete a la escombrera de San Fausto en cuatro minutos y casi sin golpes: la dinamita no aguanta un choque."},
                 D(("Rufino", "Enterrada. Que vengan ahora los Ribereños a buscar pólvora."),
                   ("Brígida", "Bien hecho. Ya no eres de fuera. En esta casa, quien carga la dinamita de los Cantero come en nuestra mesa."))],
             recompensa={"dinero": 1100}),
        dict(c, id="rc2", titulo="La caseta del río", contacto="Rufino", lugar="rv_taberna_mazo", requiere=["rc1"],
             resumen="Rufino quiere cerrar para siempre el peaje que Los Ribereños cobran en el río.",
             pasos=[
                 D(("Rufino", "Mi madre dice que la deuda se cobra entera. Yo digo que se puede ir cobrando a plazos. Empezamos por el peaje del río."),
                   ("Rufino", "Han vuelto a abrir la caseta, con el doble de hombres. Vamos los dos. Yo me encargo del cobrador y tú del resto.")),
                 {"tipo": "dar", "arma": "rv_escopeta_monte", "balas": 16},
                 {"tipo": "eliminar", "lugar": "rv_muelle_carga", "texto": "Ve al muelle de carga y acaba con Los Ribereños de la caseta del peaje.",
                  "enemigos": [{"n": 5, "clase": "rv_riberenyo"}, {"n": 1, "clase": "rv_riberenyo", "tipo": "Capataz de los Ribereños", "arma": "escopeta", "salud": 110}]},
                 {"tipo": "policia", "nivel": 2, "texto": "Media ciudad ha oído los tiros. Despista a la policía."},
                 D(("Rufino", "Ya no hay peaje. Mañana las barcazas pasan gratis por primera vez en diez años."),
                   ("Narrador", "Rufino quema la caseta con el libro de cuentas dentro. Desde el otro lado del río, alguien hace fotos con un teleobjetivo."))],
             recompensa={"dinero": 1400, "arma": "rv_escopeta_monte", "balas": 12}),
        dict(c, id="rc3", titulo="El pagaré de Rufino", contacto="Brígida", lugar="rv_taberna_mazo", requiere=["rc2"],
             resumen="Rufino debe dinero a un prestamista de Puerto Bravo que trabaja para Salcedo, y ese pagaré es una soga.",
             pasos=[
                 D(("Brígida", "Mi hijo es un imbécil con buen corazón. Pidió dinero en Puerto Bravo para comprar armas, y el que se lo prestó trabaja para Salcedo."),
                   ("Brígida", "Ese pagaré lleva la firma de un Cantero. Si Salcedo lo enseña, dirá que lo de la presa lo pagamos nosotros. Tráemelo."),
                   ("Brígida", "El prestamista despacha en la Taberna La Sirena, en el puerto de Puerto Bravo. Habla con él. Si no quiere hablar, ya sabes.")),
                 ir("taberna_puerto", "Ve a Puerto Bravo, a la Taberna La Sirena del puerto, y busca al prestamista de Salcedo."),
                 D(("Narrador", "El prestamista es un hombre pequeño con una libreta y dos guardaespaldas grandes. Sonríe al ver tu cara."),
                   ("Salcedo", "Te ahorro el viaje de vuelta: el pagaré lo tengo yo. Octavio Salcedo, encantado. El prestamista solo me lo guarda."),
                   ("Salcedo", "Te lo vendo. Tres mil euros y Rufino no vuelve a deberme nada. O podemos discutirlo de otra manera, aunque te lo desaconsejo.")),
                 _dec("rv_pagare", "Salcedo tiene el pagaré de Rufino y te lo ofrece por tres mil euros. ¿Qué haces?",
                      ("Pagar los tres mil euros", "Te cuesta dinero, pero sales de aquí sin un tiro y Salcedo pensará que se puede tratar contigo.",
                       "Salcedo cuenta los billetes despacio y te da el pagaré doblado en cuatro.", {"dinero": -3000}),
                      ("Quitárselo por las malas", "Gratis, pero Salcedo tiene guardaespaldas y la policía de Puerto Bravo está a dos calles.",
                       "Salcedo suspira, se levanta y les hace una seña a sus hombres.", {"fama": 3})),
                 si({"tipo": "eliminar", "lugar": "taberna_puerto", "ya": True, "texto": "Acaba con los guardaespaldas de Salcedo.",
                     "enemigos": [{"n": 2, "clase": "guardaespaldas", "tipo": "Guardaespaldas de Salcedo"}]}, "rv_pagare", 2),
                 si({"tipo": "policia", "nivel": 2, "texto": "La policía de Puerto Bravo viene hacia la taberna. Despístala."}, "rv_pagare", 2),
                 si(D(("Narrador", "Salcedo ha huido por la puerta de atrás. El pagaré estaba en su chaqueta, colgada de la silla.")), "rv_pagare", 2),
                 ir("rv_taberna_mazo", "Vuelve a Rocaviva, a la Taberna El Mazo, con el pagaré."),
                 D(("Brígida", "Lo quemo yo misma. Rufino, mira este papel arder y no vuelvas a firmar nada en tu vida."),
                   ("Rufino", "Lo siento, madre."),
                   ("Brígida", "Salcedo ya sabe quién eres. Desde hoy, ten cuidado también en Puerto Bravo."))],
             recompensa={"dinero": 1500}),
        dict(c, id="rc4", titulo="Once nombres", contacto="Brígida", lugar="rv_iglesia", requiere=["rc3"],
             resumen="El aniversario de la Garganta. Brígida quiere leer los once nombres en la orilla de Santa Olvido, y la inspectora Duarte te espera después.",
             pasos=[
                 D(("Brígida", "Hoy hace treinta y nueve años. Cada año leo los once nombres a la orilla del embalse, donde se ve la torre del pueblo ahogado."),
                   ("Brígida", "Este año los leo con las chapas en la mano. Acompáñame. Íñigo sabe que vamos.")),
                 {"tipo": "escoltar", "lugar": "rv_iglesia", "destino": "rv_santa_olvido", "persona": "Brígida Cantero",
                  "texto": "Acompaña a Brígida desde la colegiata hasta la orilla de Santa Olvido."},
                 {"tipo": "eliminar", "lugar": "rv_santa_olvido", "ya": True, "texto": "Los Ribereños han venido a reventar el homenaje. Protege a Brígida.",
                  "enemigos": [{"n": 4, "clase": "rv_riberenyo"}]},
                 D(("Narrador", "Cuando cesan los tiros, Brígida lee los once nombres sin que le tiemble la voz. Rufino ya no está a su lado: ha cogido el coche y ha salido detrás de la Villa Ortigosa."),
                   ("Duarte", "Un momento, antes de que vaya detrás de él. Sé que Rufino va a matar a Íñigo esta noche, y entonces ganará Salcedo: un Cantero asesino es lo que necesita."),
                   ("Duarte", "Le ofrezco un trato. Dígame dónde va a esperar Rufino y lo detengo antes de que dispare. Usted queda limpio y le pago lo que le debo por el libro de peajes.")),
                 _dec("rv_trato_c", "Rufino va a por Íñigo y la inspectora te pide que se lo entregues. ¿Qué haces?",
                      ("Ir detrás de Rufino y pararle tú", "Con Los Canteros hasta el final: alcanzas a Rufino antes de que haga una locura, sin que intervenga la policía.",
                       "Le dices a Duarte que los Cantero arreglan sus cosas solos. Ella se encoge de hombros.", {"banda": CANTEROS, "banda_puntos": 20}),
                      ("Entregar a Rufino a la inspectora", "Traicionas a los Cantero: Rufino acabará en la cárcel, como su padre, y tú cobras. Brígida no lo perdonará nunca.",
                       "Le das a Duarte la matrícula del coche de Rufino y el camino que va a coger. Ella apunta sin mirarte.",
                       {"dinero": 2500, "banda": CANTEROS, "banda_puntos": -80})),
                 si({"tipo": "perseguir", "lugar": "rv_santa_olvido", "modelo": "sedan", "nombre": "el coche de Rufino", "salud": 180, "limite": 240,
                     "texto": "Alcanza el coche de Rufino y páralo a golpes antes de que llegue a La Solana. Tienes cuatro minutos."}, "rv_trato_c", 1),
                 si(D(("Rufino", "¡Suéltame! ¡Lo tenía a tiro!"),
                      ("Brígida", "Lo tenías a tiro y él te tenía a ti. Una deuda de sangre se cobra entera, hijo, no con un muerto en una cuneta."),
                      ("Brígida", "Gracias. Has hecho lo que yo no podía. Desde hoy eres de la familia.")), "rv_trato_c", 1),
                 si(D(("Narrador", "A medianoche, dos coches patrulla cortan la carretera de La Solana. Rufino no llega a sacar la escopeta."),
                      ("Duarte", "Detenido sin un tiro. Lo ha hecho bien, aunque no sé si se lo agradecerá alguien más que yo."),
                      ("Brígida", "Mi hijo en la misma cárcel que su padre. Algún día sabré quién le vendió, y ese día habrá otra deuda.")), "rv_trato_c", 2)],
             recompensa={"dinero": 1200}),
        dict(c, id="rc5", titulo="Sangre en la cantera", contacto="Brígida", lugar="rv_taberna_mazo", requiere=["rc4"],
             resumen="Después de esa noche, alguien va a subir armado a San Fausto.",
             pasos=[
                 si(D(("Brígida", "Íñigo no se ha quedado quieto. Esta noche sube con todos sus Ribereños a la cantera, a buscar la dinamita que escondimos."),
                      ("Brígida", "Rufino y los nuestros ya están arriba. Ve con ellos. Hoy defendemos la cantera, y mañana cobramos.")), "rv_trato_c", 1),
                 si(D(("Narrador", "La taberna está vacía. En la mesa del fondo hay una chapa de lámpara clavada en la pizarra con un cuchillo."),
                      ("Brígida", "Ya sé quién vendió a mi hijo. Sube a la cantera, si te atreves. Allí te esperan los míos.")), "rv_trato_c", 2),
                 si({"tipo": "eliminar", "lugar": "rv_cantera", "texto": "Sube a la cantera de San Fausto y rechaza el asalto de Los Ribereños.",
                     "enemigos": [{"n": 5, "clase": "rv_riberenyo"}, {"n": 2, "clase": "rv_escolta_naviera"}]}, "rv_trato_c", 1),
                 si({"tipo": "eliminar", "lugar": "rv_cantera", "texto": "Sube a la cantera de San Fausto. Los Canteros te esperan para cobrarse la traición.",
                     "enemigos": [{"n": 5, "clase": "rv_cantero"}, {"n": 2, "clase": "rv_cantero_duro"}]}, "rv_trato_c", 2),
                 si(D(("Rufino", "Se han ido corriendo cuesta abajo. A la cantera no sube nadie que no sea de aquí."),
                      ("Brígida", "Ahora sí. Lo de la presa lo terminamos juntos, cuando Telmo diga.")), "rv_trato_c", 1),
                 si(D(("Narrador", "Cuando cae el último cantero, el viento vuelve a silbar entre los bloques de mármol. Abajo, en el Casco Viejo, ya nadie te mira a la cara."),
                      ("Duarte", "Sigue vivo. No sé si eso es una buena noticia para usted o una mala para mí.")), "rv_trato_c", 2)],
             recompensa={"dinero": 1800}),
    ]


# ------------------------------------------------------------------------------------ rama de la Naviera, con Valentina
def rama_naviera():
    c = {"si_clave": "rv_bando", "si_opcion": 2, "capitulo": 65}
    return [
        dict(c, id="ro1", titulo="Los libros de la Naviera", contacto="Valentina", lugar="rv_villa", requiere=["rv08"],
             resumen="Valentina necesita una prueba de la venta del embalse, y está en las oficinas de la Naviera.",
             pasos=[
                 D(("Valentina", "Para quitarle el mando a Íñigo necesito que el consejo vea lo que ha firmado. El libro mayor de la Naviera está en el despacho de mi padre, en las oficinas del puerto."),
                   ("Valentina", "De noche hay vigilantes. Yo no puedo entrar: Íñigo ha cambiado las cerraduras y me ha quitado la llave.")),
                 {"tipo": "sigilo", "lugar": "rv_naviera", "guardias": 4, "objeto": "el libro mayor de la Naviera",
                  "texto": "Entra en las oficinas de la Naviera y llega al despacho sin que te oigan los vigilantes. Agáchate con la X y no corras."},
                 ir("rv_villa", "Vuelve a la Villa Ortigosa con el libro mayor."),
                 D(("Valentina", "Aquí está. Venta de los derechos del agua de Peñanegra a Inversiones Albor, de Puerto Bravo. Firma: Íñigo Ortigosa. Representante del comprador: Octavio Salcedo."),
                   ("Valentina", "Y una cláusula: si la presa sufre daños antes de la firma, la Naviera cobra el seguro y Albor se queda el agua igual. Mi hermano gana de las dos maneras."),
                   ("Aurelio", "Valentina... ¿Quién es esta persona? ¿Qué haces con mis libros?"),
                   ("Valentina", "Vuelve a la cama, papá. Esta persona está arreglando lo que vosotros rompisteis."))],
             recompensa={"dinero": 1100}),
        dict(c, id="ro2", titulo="El abogado de Puerto Bravo", contacto="Valentina", lugar="rv_villa", requiere=["ro1"],
             resumen="El abogado Montalvo puede llevar el caso al consejo, pero Salcedo le vigila en Puerto Bravo.",
             pasos=[
                 D(("Valentina", "El abogado que iba a ver en la estación es Montalvo. Está en el Hotel Miramar de Puerto Bravo y no se atreve a salir: los hombres de Salcedo le esperan en el vestíbulo."),
                   ("Valentina", "Tráemelo. Hay un tren a Rocaviva cada pocas horas. Llévale hasta la estación de Puerto Bravo y que suba.")),
                 ir("hotel", "Ve a Puerto Bravo, al Hotel Miramar, a buscar al abogado Montalvo."),
                 D(("Montalvo", "¿Le manda la señorita Ortigosa? Gracias a Dios. Llevo dos días comiendo de la máquina del pasillo."),
                   ("Montalvo", "Abajo hay tres hombres de Salcedo. Si me ven salir, no llego a la estación.")),
                 {"tipo": "escoltar", "lugar": "hotel", "destino": "puerto_bravo_tren", "persona": "el abogado Montalvo",
                  "texto": "Acompaña al abogado Montalvo desde el Hotel Miramar hasta la estación de tren de Puerto Bravo."},
                 {"tipo": "eliminar", "lugar": "puerto_bravo_tren", "ya": True, "texto": "Los hombres de Salcedo han llegado al andén. Que Montalvo suba al tren.",
                  "enemigos": [{"n": 3, "clase": "guardaespaldas", "tipo": "Hombre de Salcedo"}]},
                 D(("Montalvo", "El tren ya se mueve. Dígale a la señorita Ortigosa que mañana tiene el recurso en el juzgado."),
                   ("Narrador", "Desde el andén ves a Salcedo en la cafetería de la estación. Levanta su taza hacia ti, como si brindara."))],
             recompensa={"dinero": 1300}),
        dict(c, id="ro3", titulo="El furgón de los sobornos", contacto="Valentina", lugar="rv_villa", requiere=["ro2"],
             resumen="Íñigo va a comprar el voto del consejo con el dinero de la Naviera, y sale hoy del banco.",
             pasos=[
                 D(("Valentina", "Íñigo ha sacado doscientos mil euros de la Caja de la Sierra para comprar al consejo. Los lleva un furgón de la Naviera."),
                   ("Valentina", "Si ese dinero desaparece, el consejo vota con la cabeza y no con el bolsillo. Quítaselo y escóndelo en el desguace de la Escoria.")),
                 {"tipo": "robar", "lugar": "rv_banco", "modelo": "rv_berlina", "nombre": "la berlina blindada de la Naviera", "busqueda": 2,
                  "texto": "Hazte con la berlina de la Naviera que espera junto a la Caja de la Sierra."},
                 {"tipo": "entregar", "lugar": "rv_desguace", "limite": 300, "salud_min": 40,
                  "texto": "Lleva la berlina al Desguace La Escoria en cinco minutos, con la policía detrás."},
                 D(("Valentina", "Doscientos mil. Mañana el consejo vota a ciegas, como debe ser."),
                   ("Valentina", "Íñigo sabe que he sido yo. Esta noche hay cena en la villa y quiere verte. Ten cuidado con lo que te ofrezca."))],
             recompensa={"dinero": 1500}),
        dict(c, id="ro4", titulo="La cena de los Ortigosa", contacto="Íñigo", lugar="rv_villa", requiere=["ro3"],
             resumen="Íñigo Ortigosa te invita a cenar. Quiere hacerte una oferta.",
             pasos=[
                 D(("Íñigo", "Siéntate. El cordero es de nuestros pastos, y el vino de nuestras viñas. Todo lo que ves en esta mesa es nuestro, y quiero que sigas viéndolo."),
                   ("Íñigo", "Mi hermana es idealista. Los idealistas acaban mal en Rocaviva. Te ofrezco el doble de lo que te paga, y una parte del agua cuando la vendamos."),
                   ("Íñigo", "Solo tienes que traerla mañana al embarcadero. Sin abogados, sin consejo. Hablaremos como hermanos."),
                   ("Valentina", "No le escuches. Mi hermano no habla como hermano desde que mamá murió.")),
                 _dec("rv_trato_o", "Íñigo te ofrece el doble y una parte de la venta del agua si le entregas a Valentina. ¿Qué haces?",
                      ("Quedarte con Valentina", "Con Valentina hasta el final: rechazas a Íñigo delante de todos, y eso tiene consecuencias inmediatas.",
                       "Dejas la copa sobre el mantel. Íñigo sonríe sin ganas y llama a sus escoltas.", {"fama": 2}),
                      ("Vender a Valentina a su hermano", "Traicionas a Valentina: cobras ahora y cada medianoche, y Rocaviva pierde a la única Ortigosa decente.",
                       "Íñigo te sirve otra copa. Valentina se levanta de la mesa sin decir nada.", {"dinero": 4000, "renta": 150, "banda": RIBERENOS, "banda_puntos": 50})),
                 si({"tipo": "eliminar", "lugar": "rv_villa", "ya": True, "texto": "Los escoltas de Íñigo os rodean en el comedor. Saca a Valentina de aquí.",
                     "enemigos": [{"n": 4, "clase": "rv_escolta_naviera"}]}, "rv_trato_o", 1),
                 si(D(("Valentina", "Íñigo ha huido por el jardín. Ya no hay vuelta atrás: o él o yo."),
                      ("Aurelio", "Hija... Haz lo que tengas que hacer. Yo ya no tengo fuerzas para ser un Ortigosa.")), "rv_trato_o", 1),
                 si(ir("rv_embarcadero", "Ve al embarcadero del Puerto Fluvial a la hora acordada, con Valentina."), "rv_trato_o", 2),
                 si(D(("Narrador", "Valentina baja al embarcadero creyendo que vais a coger una lancha río abajo. Íñigo la espera en el muelle con dos Ribereños."),
                      ("Valentina", "Tú también. Debí imaginarlo."),
                      ("Íñigo", "Nadie le va a hacer daño, hermana. Solo vas a descansar una temporada lejos de los papeles.")), "rv_trato_o", 2)],
             recompensa={"dinero": 1200}),
        dict(c, id="ro5", titulo="El testamento", contacto="Aurelio", lugar="rv_villa", requiere=["ro4"],
             resumen="Don Aurelio ha cambiado su testamento, y en Rocaviva un testamento es una sentencia.",
             pasos=[
                 si(D(("Aurelio", "He firmado otro testamento. La Naviera es para Valentina. Pero solo vale si llega a la notaría, a la radio y a la comisaría antes del alba."),
                      ("Aurelio", "Íñigo tiene gente en las tres. Lleva las tres copias, rápido, y que nadie las pare.")), "rv_trato_o", 1),
                 si({"tipo": "ruta", "puntos": ["rv_notaria", "rv_radio", "rv_comisaria"], "limite": 300,
                     "texto": "Lleva las copias del testamento a la Notaría Carvajal, a Radio Rocaviva y a la comisaría, por ese orden, en cinco minutos."}, "rv_trato_o", 1),
                 si(D(("Valentina", "Tres copias, tres testigos. Ni mi hermano puede romper eso."),
                      ("Aurelio", "Gracias. Hace cuarenta años mi padre me pidió que callara. Ojalá alguien me hubiera pedido lo contrario.")), "rv_trato_o", 1),
                 si(D(("Íñigo", "Mi padre ha firmado un testamento nuevo y Valentina se ha escapado del sitio donde la tenía. Va camino de Puerto Bravo en el coche de Montalvo."),
                      ("Íñigo", "Si llega con ese papel al juzgado, tú y yo nos quedamos sin agua. Para el coche. No le hagas daño, solo para el coche.")), "rv_trato_o", 2),
                 si({"tipo": "perseguir", "lugar": "rv_villa", "modelo": "sedan", "nombre": "el coche del abogado Montalvo", "salud": 170, "limite": 240,
                     "texto": "Alcanza el coche del abogado y páralo a golpes antes de que salga de Rocaviva. Tienes cuatro minutos."}, "rv_trato_o", 2),
                 si(D(("Narrador", "El coche acaba contra el quitamiedos. Montalvo sale tambaleándose y Valentina se queda dentro, mirándote, con el testamento en el regazo."),
                      ("Íñigo", "Buen trabajo, socio. El papel, para mí. Mi hermana, a la villa. Y tú, a cobrar.")), "rv_trato_o", 2)],
             recompensa={"dinero": 1800}),
    ]


# ------------------------------------------------------------------------------------ rama de Los del Horno
def rama_horno():
    c = {"si_clave": "rv_bando", "si_opcion": 3, "capitulo": 66}
    return [
        dict(c, id="rh1", titulo="Octavillas", contacto="Carmela", lugar="rv_casa_pueblo", requiere=["rv08"], vehiculo_libre=True,
             resumen="Los del Horno convocan una asamblea en la fundición, y hay que avisar a toda la ciudad antes de que lo prohíba el ayuntamiento.",
             pasos=[
                 D(("Carmela", "Mañana hay asamblea en la fundición: obreros, canteros, barqueros, quien quiera. Que la ciudad sepa lo que traman en la presa."),
                   ("Carmela", "El ayuntamiento la prohibirá en cuanto se entere, así que hay que avisar a todos esta misma tarde. Coge el furgón de la Colonia y reparte las octavillas.")),
                 {"tipo": "robar", "lugar": "rv_casa_pueblo", "modelo": "rv_furgon", "nombre": "el furgón de la Colonia", "abierto": True,
                  "texto": "Sube al furgón de la Colonia, que está en la puerta de la Casa del Pueblo."},
                 {"tipo": "ruta", "puntos": ["rv_mercado_abastos", "rv_estacion", "rv_plaza_mayor", "rv_remolcador", "rv_taberna_colada"], "limite": 330,
                  "texto": "Reparte las octavillas en el mercado, la estación, la Plaza Mayor, El Remolcador y La Colada, por ese orden, en cinco minutos y medio."},
                 D(("Carmela", "Toda la ciudad lo sabe. Mañana la fundición se llena."),
                   ("Severino", "La primera asamblea en veinticinco años. Me tiemblan las manos como el día del último colado."))],
             recompensa={"dinero": 1000}),
        dict(c, id="rh2", titulo="El horno frío", contacto="Severino", lugar="rv_casa_pueblo", requiere=["rh1"],
             resumen="Esta noche, antes de la asamblea, los hombres de Salcedo quieren desmontar la nave de la fundición.",
             pasos=[
                 D(("Severino", "Nos han avisado de que esta noche entra una cuadrilla en la fundición, con sopletes. Quieren dejarla sin techo antes de la asamblea."),
                   ("Severino", "Mira primero quién viene y cuántos son. Luego, Carmela y los chicos te esperan para echarlos.")),
                 {"tipo": "vigilar", "lugar": "rv_fundicion", "segundos": 45, "radio": 25,
                  "resultado": "Llegan dos furgonetas. Bajan seis hombres con sopletes y una caja de herramientas con el logotipo de Inversiones Albor. Dos de ellos van armados.",
                  "texto": "Vigila la fundición sin que te vean. Cuando oigas pasos, quédate quiet[o|a] o agáchate con la X."},
                 {"tipo": "eliminar", "lugar": "rv_fundicion", "ya": True, "texto": "Echa a la cuadrilla de Salcedo de la fundición.",
                  "enemigos": [{"n": 4, "clase": "maton", "tipo": "Desguazador de Albor", "arma": "rv_martillo"}, {"n": 2, "clase": "guardaespaldas", "tipo": "Hombre de Salcedo"}]},
                 D(("Carmela", "Ni una chapa se han llevado. Mañana la asamblea tiene techo."),
                   ("Severino", "Albor. Inversiones Albor, de Puerto Bravo. Ya tiene nombre el que paga."))],
             recompensa={"dinero": 1200}),
        dict(c, id="rh3", titulo="La caja de resistencia", contacto="Carmela", lugar="rv_casa_pueblo", requiere=["rh2"],
             resumen="Alguien ha robado la caja de resistencia de la huelga durante la asamblea.",
             pasos=[
                 D(("Carmela", "Mientras hablaba Severino, alguien se ha llevado la caja de resistencia: tres mil euros de cuotas de los jubilados."),
                   ("Carmela", "Un chaval del barrio dice que vio a un Ribereño salir con ella hacia el mercado. Está desayunando allí como si nada. Síguele hasta su escondite.")),
                 {"tipo": "seguir", "lugar": "rv_mercado_abastos", "destino": "rv_muelle_carga", "persona": "el Ribereño de la caja",
                  "texto": "Ve al Mercado de Abastos y sigue al Ribereño sin que te descubra. Guíate por sus pasos."},
                 {"tipo": "eliminar", "lugar": "rv_muelle_carga", "ya": True, "texto": "El Ribereño te ha llevado hasta su guarida. Recupera la caja.",
                  "enemigos": [{"n": 3, "clase": "rv_riberenyo"}, {"n": 1, "clase": "rv_riberenyo", "tipo": "El Ribereño de la caja", "intimidar": True, "salud": 70}]},
                 {"tipo": "recoger", "lugar": "rv_muelle_carga", "objeto": "la caja de resistencia del Horno", "texto": "Recoge la caja de resistencia."},
                 ir("rv_casa_pueblo", "Vuelve a la Casa del Pueblo con la caja."),
                 D(("Carmela", "Está entera. Y dentro hay algo que no es nuestro: un sobre con el membrete de un hotel de Puerto Bravo."),
                   ("Severino", "Una invitación a cenar en el Hotel Miramar. Con tu nombre. Salcedo quiere conocerte."))],
             recompensa={"dinero": 1300}),
        dict(c, id="rh4", titulo="La oferta de Salcedo", contacto="Salcedo", lugar="hotel", requiere=["rh3"],
             resumen="Octavio Salcedo te espera en el Hotel Miramar de Puerto Bravo con una oferta.",
             pasos=[
                 D(("Salcedo", "Siéntese. Octavio Salcedo, de Inversiones Albor. No soy un monstruo: soy un comprador, y en Rocaviva todo está en venta desde hace cuarenta años."),
                   ("Salcedo", "Sus amigos del Horno van a ocupar la fundición el lunes. Si yo sé a qué hora entran y por dónde, la policía los saca sin heridos y todos contentos."),
                   ("Salcedo", "Cinco mil euros ahora y trescientos cada día mientras dure la venta del agua. Es más de lo que ganó Severino en toda su vida.")),
                 _dec("rv_trato_h", "Salcedo te ofrece cinco mil euros y una renta diaria por el plan de la ocupación de la fundición. ¿Qué haces?",
                      ("Rechazarlo y avisar a Severino", "Con Los del Horno hasta el final. Salcedo no se va a quedar quieto.",
                       "Te levantas y dejas la servilleta sobre el plato. Salcedo no se inmuta.", {"fama": 2, "banda": HORNO, "banda_puntos": 20}),
                      ("Venderle el plan de la ocupación", "Traicionas a Los del Horno: cobras ahora y cada medianoche, y la policía desalojará la fundición contigo como chivato.",
                       "Le escribes en una servilleta la hora y la puerta. Salcedo la dobla y se la guarda en el bolsillo del pecho.",
                       {"dinero": 5000, "renta": 300, "banda": HORNO, "banda_puntos": -80})),
                 si({"tipo": "perseguir", "lugar": "hotel", "modelo": "lujo", "nombre": "el coche del chófer de Salcedo", "salud": 200, "limite": 240,
                     "texto": "El chófer de Salcedo sale hacia Rocaviva para avisar a los Ribereños. Alcánzalo y destroza su coche antes de cuatro minutos."}, "rv_trato_h", 1),
                 si(D(("Severino", "Te ofreció dinero y le diste en las narices. Eso en el Horno no se olvida."),
                      ("Carmela", "Pues ahora va a por nosotros con todo. Que venga.")), "rv_trato_h", 1),
                 si(D(("Narrador", "Al salir del hotel te vibra el móvil. Es Carmela: «¿Dónde estás? Te esperamos en la Casa del Pueblo para preparar lo del lunes»."),
                      ("Salcedo", "No ponga esa cara. En esta vida todos le debemos algo a alguien. Usted acaba de cobrar.")), "rv_trato_h", 2)],
             recompensa={"dinero": 1000}),
        dict(c, id="rh5", titulo="El último colado", contacto="Severino", lugar="rv_casa_pueblo", requiere=["rh4"],
             resumen="El lunes de la ocupación de la fundición.",
             pasos=[
                 si(D(("Severino", "Hoy encendemos el horno pequeño, el de pruebas. Una colada simbólica, con el bronce que salvaste del camión."),
                      ("Severino", "Los Ribereños vendrán a desalojarnos antes de que llegue la televisión. Hay que aguantar.")), "rv_trato_h", 1),
                 si({"tipo": "eliminar", "lugar": "rv_fundicion", "texto": "Ve a la fundición y aguanta el asalto de Los Ribereños mientras se hace la colada.",
                     "enemigos": [{"n": 6, "clase": "rv_riberenyo"}, {"n": 2, "clase": "rv_escolta_naviera"}]}, "rv_trato_h", 1),
                 si(D(("Narrador", "El bronce cae en el molde con un resplandor naranja. Por primera vez en veinticinco años, sale humo de una chimenea de los Altos Hornos."),
                      ("Carmela", "Que lo vea toda la sierra. El Horno no está muerto.")), "rv_trato_h", 1),
                 si(D(("Narrador", "A las seis de la mañana, la policía entra por la puerta que escribiste en la servilleta. Desalojan la fundición sin un herido. A Severino se lo llevan esposado."),
                      ("Carmela", "Solo había una persona fuera de la asamblea que sabía la puerta. Solo una.")), "rv_trato_h", 2),
                 si({"tipo": "eliminar", "lugar": "rv_casa_pueblo", "ya": True, "texto": "Carmela y los del Horno van a por ti. Sal de la Casa del Pueblo con vida.",
                     "enemigos": [{"n": 4, "clase": "rv_hornero"}, {"n": 1, "clase": "rv_hornero", "tipo": "Carmela Ruiz", "intimidar": True, "salud": 90}]}, "rv_trato_h", 2),
                 si(D(("Carmela", "Mátame, si quieres. Ya has matado al Horno."),
                      ("Narrador", "Carmela se queda sentada en el suelo, entre los carteles de las huelgas antiguas. No vuelve a mirarte.")), "rv_trato_h", 2)],
             recompensa={"dinero": 1800}),
    ]


# ------------------------------------------------------------------------------------ el tronco común del final
def tronco_final():
    return [
        {"id": "rv09", "titulo": "La carretera de la sierra", "capitulo": 63, "contacto": "Encarna", "lugar": "bar_gaviota", "requiere": ["rv08"],
         "resumen": "Encarna te llama desde Puerto Bravo: un mensajero de Salcedo sale hacia Rocaviva con el contrato del agua.",
         "pasos": [
             D(("Encarna", "Te llamo porque aquí también se oye lo de Rocaviva. Un hombre de Salcedo ha estado comiendo en mi barra y hablando más de la cuenta."),
               ("Encarna", "Lleva el contrato del agua firmado por la empresa, en un coche gris, para que lo firmen los Ortigosa esta noche. Sale ahora mismo hacia la sierra."),
               ("Paco", "Estoy en Puerto Bravo con la barcaza. Si ese papel no llega, la venta se retrasa una semana, y una semana es mucho tiempo para Telmo.")),
             {"tipo": "perseguir", "lugar": "pb_salida_rocaviva", "modelo": "sedan", "nombre": "el coche gris del mensajero de Salcedo", "salud": 200, "limite": 300,
              "texto": "Alcanza al mensajero de Salcedo antes de que salga a la carretera de la sierra y destroza su coche. Tienes cinco minutos."},
             {"tipo": "recoger", "aqui": True, "objeto": "el contrato del agua de Peñanegra", "texto": "Recoge el contrato, que ha salido volando del coche."},
             ir("bar_gaviota", "Vuelve al Bar La Gaviota con el contrato."),
             D(("Encarna", "Así que ese es el papel que vale una ciudad. Parece poca cosa."),
               ("Paco", "Una semana de margen. Sube a Rocaviva y díselo a Telmo: el guarda tiene algo que darte, me lo ha dicho por la radio de la barcaza."))],
         "recompensa": {"dinero": 1500}},
        {"id": "rv10", "titulo": "El cuaderno del guarda", "capitulo": 67, "contacto": "Telmo", "lugar": "rv_casa_guarda", "requiere": ["rv09"],
         "requiere_alguna": "rc3 ro3 rh3",
         "resumen": "A Telmo le han dado una paliza y han registrado su casa. Lo que buscaban está escondido en Santa Olvido.",
         "pasos": [
             D(("Narrador", "La puerta de la casa del guarda está reventada. Telmo está sentado en la cocina, con la cara hinchada y el barómetro roto a sus pies."),
               ("Telmo", "Buscaban mi cuaderno. No lo han encontrado, porque no está aquí. Lo escondí donde no va nadie: en la casa de mi padre, en Santa Olvido."),
               ("Telmo", "Este verano el agua ha bajado tanto que se puede llegar andando por la orilla. Ahí está todo: las grietas, y lo de 1987. Mi padre lo apuntó la misma noche.")),
             {"tipo": "recoger", "lugar": "rv_santa_olvido", "objeto": "el cuaderno de la presa, envuelto en hule", "texto": "Ve a la orilla de Santa Olvido y recoge el cuaderno de la presa entre las ruinas de la casa del guarda."},
             {"tipo": "eliminar", "lugar": "rv_santa_olvido", "ya": True, "texto": "Te han seguido. Los Ribereños quieren el cuaderno.",
              "enemigos": [{"n": 4, "clase": "rv_riberenyo"}, {"n": 1, "clase": "rv_escolta_naviera"}]},
             ir("rv_casa_guarda", "Vuelve a la casa del guarda con el cuaderno."),
             D(("Telmo", "Léelo tú, que yo ya me lo sé de memoria."),
               ("Narrador", "Doce de marzo de 1987. Orden de don Fausto Ortigosa: subir la cota del embalse dos metros esta noche. Aviso a la mina: no se da. Firmado: el guarda, Ignacio Arrieta."),
               ("Telmo", "Mi padre lo apuntó y calló. Cuarenta años callando. Ahora el cuaderno es tuyo. Haz con él lo que la ciudad necesite."),
               ("Duarte", "Sé que lo tiene. Con ese cuaderno puedo reabrir lo de la Garganta y meter a los Ortigosa y a Salcedo donde deben estar. Démelo a mí.")),
             _dec("rv_carta", "Tienes el cuaderno de la presa, con la orden de 1987 y las grietas de hoy. La inspectora Duarte te lo pide. ¿Qué haces con él?",
                  ("Dárselo a la inspectora Duarte", "La ley: Duarte reabrirá el caso de la Garganta y perseguirá la venta del agua. La ciudad sabrá la verdad, aunque tu bando quizá esperaba otra cosa.",
                   "Duarte guarda el cuaderno en una bolsa de pruebas y firma el recibo con tu nombre.", {"fama": 4}),
                  ("Guardártelo", "El cuaderno se queda contigo: para tu bando, o para ti. Con él se puede cobrar una deuda de sangre, o se puede vender muy caro.",
                   "Le dices a Duarte que el cuaderno aún no está listo para un juzgado. Ella aprieta los labios y se va.", {"fama": -1}))],
         "recompensa": {"dinero": 1600}},
        {"id": "rv11", "titulo": "La noche del aliviadero", "capitulo": 67, "contacto": "Telmo", "lugar": "rv_casa_guarda", "requiere": ["rv10"],
         "requiere_alguna": "rc5 ro5 rh5",
         "resumen": "Esta noche Íñigo y Salcedo vuelan la compuerta del aliviadero. Hay que bajar a la galería.",
         "pasos": [
             D(("Telmo", "Es esta noche. El embalse está al máximo y han cerrado el desagüe de fondo para que empuje más. Están dentro, cargando la galería."),
               ("Telmo", "La galería tiene una sola entrada, la de la caseta de válvulas. Entra sin que te oigan y quítales el detonador antes de que conecten los cables."),
               ("Dani", "¿Y si me oyen?"),
               ("Telmo", "Si te oyen, corre hacia arriba. Hacia abajo solo hay agua.")),
             {"tipo": "dar", "balas_arma": "pistola", "balas": 24},
             {"tipo": "sigilo", "lugar": "rv_presa", "guardias": 4, "objeto": "el detonador de la galería",
              "texto": "Entra en la galería de la presa por la caseta de válvulas y llega hasta el detonador sin que te oigan. Agáchate con la X y no corras."},
             {"tipo": "eliminar", "lugar": "rv_presa", "ya": True, "texto": "Te han descubierto con el detonador en la mano. Acaba con los Ribereños de la galería.",
              "enemigos": [{"n": 5, "clase": "rv_riberenyo"}, {"n": 2, "clase": "rv_escolta_naviera"}]},
             D(("Narrador", "Arriba, en la carretera de la presa, arranca un coche con las luces apagadas. Es Íñigo Ortigosa, y a su lado va Salcedo con un maletín en las rodillas.")),
             {"tipo": "perseguir", "lugar": "rv_presa", "modelo": "rv_berlina", "nombre": "la berlina de Íñigo Ortigosa", "salud": 260, "limite": 300,
              "texto": "Alcanza la berlina de Íñigo y Salcedo antes de que salgan de Rocaviva y destrózala. Tienes cinco minutos."},
             D(("Íñigo", "¡Para! ¡Para, que me rindo! Ha sido idea de Salcedo, yo solo firmaba."),
               ("Salcedo", "Qué poca clase, Íñigo. Bueno, ha ganado usted esta partida. Ahora dígame: ¿quién va a cobrar la deuda?"),
               ("Telmo", "La presa aguanta. Esta noche, por lo menos, aguanta. Lo demás ya no es cosa del agua: es cosa tuya."))],
         "recompensa": {"dinero": 2500}},
    ]


# ------------------------------------------------------------------------------------ los cinco finales
def finales():
    base = {"capitulo": 67, "requiere": ["rv11"]}
    traidor = "rv_trato_c:2, rv_trato_o:2, rv_trato_h:2"
    return [
        dict(base, id="rvf1", titulo="La verdad de Santa Olvido", contacto="Nieves", lugar="rv_radio", si_clave="rv_carta", si_opcion=1,
             resumen="Con el cuaderno en manos de la inspectora, Nieves quiere contarlo en directo, con Telmo al micrófono.",
             final_titulo="Rocaviva: la verdad de Santa Olvido",
             final="Telmo lee el cuaderno de su padre en directo por Radio Rocaviva y media sierra lo escucha en silencio. Duarte detiene a Íñigo Ortigosa y a Octavio Salcedo, el juzgado anula la venta del agua y, "
                   "en la colegiata, alguien añade a la lápida de los once mineros una línea nueva: no fue un accidente. Las deudas de sangre no se cobran: se reconocen.",
             pasos=[
                 D(("Nieves", "La inspectora tiene el cuaderno, y yo tengo un micrófono. Esta noche Telmo lo lee en directo, y que lo oiga toda la sierra."),
                   ("Nieves", "Íñigo ha mandado gente a la casa del guarda para que Telmo no llegue a la radio. Tráemelo.")),
                 {"tipo": "escoltar", "lugar": "rv_casa_guarda", "destino": "rv_radio", "persona": "Telmo Arrieta",
                  "texto": "Acompaña a Telmo desde la casa del guarda hasta Radio Rocaviva."},
                 {"tipo": "eliminar", "lugar": "rv_radio", "ya": True, "texto": "Los últimos Ribereños de Íñigo intentan cortar la emisión. Que Telmo llegue al micrófono.",
                  "enemigos": [{"n": 4, "clase": "rv_riberenyo"}]},
                 D(("Nieves", "Estamos en el aire. Adelante, Telmo."),
                   ("Telmo", "Me llamo Telmo Arrieta, guarda de la presa de Peñanegra, como mi padre. Esto es lo que mi padre apuntó la noche del doce de marzo de 1987."),
                   ("Duarte", "Íñigo Ortigosa y Octavio Salcedo, quedan detenidos. Lo de la Garganta se reabre mañana."),
                   ("Brígida", "Cuarenta años. Mi Ezequiel no mandó a nadie a morir. Ahora lo sabe toda la sierra. Con eso me basta.")),
                 si(D(("Duarte", "Y usted, no crea que no sé lo que hizo en su día. Hoy no se lo voy a cobrar. Pero lo tengo apuntado, como el guarda.")),
                    "rv_trato_c", 2),
                 si(D(("Duarte", "Y usted, no crea que no sé lo que hizo en su día. Hoy no se lo voy a cobrar. Pero lo tengo apuntado, como el guarda.")),
                    "rv_trato_o", 2),
                 si(D(("Duarte", "Y usted, no crea que no sé lo que hizo en su día. Hoy no se lo voy a cobrar. Pero lo tengo apuntado, como el guarda.")),
                    "rv_trato_h", 2)],
             recompensa={"dinero": 4000}),
        dict(base, id="rvf2", titulo="Sangre por sangre", contacto="Brígida", lugar="rv_taberna_mazo", si_cruce="rv_carta:2, rv_bando:1, rv_trato_c:1",
             resumen="Brígida tiene el cuaderno, y la deuda de sangre se cobra entera.",
             final_titulo="Rocaviva: sangre por sangre",
             final="La Naviera Ortigosa arde una noche de agosto y nadie llama a los bomberos hasta el alba. Íñigo y Salcedo desaparecen; dicen que el embalse se los tragó como a Santa Olvido. "
                   "Brígida Cantero manda en Rocaviva desde la mesa del fondo de El Mazo, y en la ciudad ya nadie cobra peaje en el río. Nadie se atreve a preguntar qué se cobra ahora, ni a quién.",
             pasos=[
                 D(("Brígida", "El cuaderno lo dice: don Fausto Ortigosa dio la orden. Su nieto ha querido repetirla. Ya no hay nada que hablar."),
                   ("Rufino", "Íñigo y Salcedo están encerrados en las oficinas de la Naviera, con los últimos Ribereños. Esperan un abogado."),
                   ("Brígida", "Pues que esperen. Ve con Rufino. Esta noche se cobra la deuda, entera.")),
                 {"tipo": "eliminar", "lugar": "rv_naviera", "texto": "Ve con Los Canteros a las oficinas de la Naviera y acaba con los Ribereños que protegen a Íñigo y a Salcedo.",
                  "enemigos": [{"n": 6, "clase": "rv_riberenyo"}, {"n": 2, "clase": "rv_escolta_naviera"}]},
                 {"tipo": "policia", "nivel": 3, "texto": "Duarte ha mandado a toda la comisaría. Despístalos."},
                 D(("Narrador", "Las llamas salen por las ventanas de la Naviera y se reflejan en el río. Brígida lo mira desde el puente, con las once chapas en la mano."),
                   ("Brígida", "Ya está, Ezequiel. Entera."))],
             recompensa={"dinero": 5000}),
        dict(base, id="rvf3", titulo="La heredera de la Naviera", contacto="Valentina", lugar="rv_villa", si_cruce="rv_carta:2, rv_bando:2, rv_trato_o:1",
             resumen="Con el cuaderno en tu mano, Valentina puede quedarse con la Naviera y cambiarlo todo desde dentro.",
             final_titulo="Rocaviva: la heredera de la Naviera",
             final="El consejo de la Naviera nombra presidenta a Valentina Ortigosa con el cuaderno del guarda encima de la mesa. Anula la venta del agua, paga la reparación de la presa y "
                   "entrega a cada familia de la Garganta una pensión que llega cuarenta años tarde. Íñigo se marcha de Rocaviva y Salcedo vuelve a Puerto Bravo con el maletín vacío. "
                   "Tú tienes un despacho en el puerto fluvial, y nadie sabe muy bien a qué te dedicas.",
             pasos=[
                 D(("Valentina", "Con el cuaderno, el consejo no puede mirar a otro lado. Pero Íñigo ha convocado a sus Ribereños en la junta para votar a la fuerza."),
                   ("Valentina", "Llévame a las oficinas de la Naviera. Entro yo, con el cuaderno. Tú encárgate de que nadie me pare en la puerta.")),
                 {"tipo": "escoltar", "lugar": "rv_villa", "destino": "rv_naviera", "persona": "Valentina Ortigosa",
                  "texto": "Acompaña a Valentina desde la villa hasta las oficinas de la Naviera."},
                 {"tipo": "eliminar", "lugar": "rv_naviera", "ya": True, "texto": "Los Ribereños de Íñigo cierran la puerta de la junta. Ábrele paso a Valentina.",
                  "enemigos": [{"n": 5, "clase": "rv_riberenyo"}, {"n": 1, "clase": "rv_escolta_naviera", "tipo": "Jefe de escoltas de Íñigo", "salud": 130}]},
                 D(("Valentina", "Señores del consejo: esto es lo que hizo mi abuelo, y esto es lo que quería hacer mi hermano. Votemos."),
                   ("Aurelio", "Yo voto con mi hija. Por una vez en la vida, voto lo que debo."),
                   ("Íñigo", "Os arrepentiréis. Todos. Rocaviva no es una ciudad para gente decente.")),
                 {"tipo": "dar", "dinero": 2000}],
             recompensa={"dinero": 4500}),
        dict(base, id="rvf4", titulo="El Horno encendido", contacto="Severino", lugar="rv_casa_pueblo", si_cruce="rv_carta:2, rv_bando:3, rv_trato_h:1",
             resumen="Con el cuaderno, Los del Horno pueden negociar la ciudad entera. Pero primero hay que llegar a la mesa.",
             final_titulo="Rocaviva: el Horno encendido",
             final="Con el cuaderno sobre la mesa, la Naviera firma lo que nunca habría firmado: la fundición pasa a una cooperativa de sus antiguos obreros, el agua del embalse sigue siendo del valle "
                   "y la presa se repara con el dinero del seguro. El primer colado sale en primavera. Severino llora delante de todos y Carmela le deja hacerlo. Desde entonces, en la Casa del Pueblo, "
                   "tu taza es la que no se friega nunca.",
             pasos=[
                 D(("Severino", "Con el cuaderno no queremos venganza: queremos la fundición, el agua y que se repare la presa. Lo vamos a negociar en el ayuntamiento."),
                   ("Carmela", "La Naviera ha mandado a sus últimos Ribereños a la Plaza Mayor para que no lleguemos. Tú vas delante, con el furgón, y nosotros detrás.")),
                 {"tipo": "eliminar", "lugar": "rv_plaza_mayor", "texto": "Ve a la Plaza Mayor y despeja el camino al ayuntamiento.",
                  "enemigos": [{"n": 6, "clase": "rv_riberenyo"}]},
                 ir("rv_ayuntamiento", "Entra en el Ayuntamiento de Rocaviva con el cuaderno."),
                 D(("Severino", "Aquí está el cuaderno. La orden de 1987 y las grietas de ahora. O firman lo que pedimos, o mañana lo lee la radio."),
                   ("Aurelio", "Firmo. Mi hijo está detenido y a mí ya no me quedan años para mentir. Que el horno vuelva a ser vuestro."),
                   ("Carmela", "¿Has oído? Vuestro. Vuestro, Severino.")),
                 {"tipo": "dar", "dinero": 1500}],
             recompensa={"dinero": 4000}),
        dict(base, id="rvf5", titulo="El rey de la roca", contacto="Salcedo", lugar="rv_naviera", si_cruce="rv_carta:2, " + traidor, si_cruce_min=2,
             resumen="Tienes el cuaderno, has cobrado de todos y ya nadie en Rocaviva se fía de ti. Es el momento de cobrar a lo grande.",
             final_titulo="Rocaviva: el rey de la roca",
             final="Con el cuaderno guardado en una caja de seguridad, Rocaviva entera trabaja para ti: la Naviera te paga por callar, Salcedo por no publicarlo y los Ribereños cobran peaje en tu nombre. "
                   "En la colegiata nadie se sienta en tu banco. Has saldado todas las deudas de la ciudad convirtiéndolas en una sola: la que todos tienen contigo.",
             pasos=[
                 D(("Salcedo", "Así que el cuaderno lo tiene usted. Y no se lo ha dado a nadie. Me gusta usted: es la única persona de Rocaviva que entiende lo que vale una deuda."),
                   ("Salcedo", "Propongo un reparto. Albor compra el agua, la Naviera cobra el seguro y usted cobra de los dos por guardar silencio. Los Ribereños pasan a obedecerle."),
                   ("Íñigo", "Yo firmo lo que haga falta. Pero los del Horno y los Cantero que quedan no van a dejar que salgas de aquí.")),
                 {"tipo": "eliminar", "lugar": "rv_naviera", "ya": True, "texto": "Los que traicionaste vienen a por ti. Que nadie te quite el cuaderno.",
                  "enemigos": [{"n": 3, "clase": "rv_cantero"}, {"n": 3, "clase": "rv_hornero"}, {"n": 1, "clase": "rv_cantero_duro"}]},
                 D(("Narrador", "Cuando se hace el silencio, Íñigo firma con la mano temblando y Salcedo sonríe. Por la ventana se ve el embalse, quieto, verde, esperando."),
                   ("Salcedo", "Bienvenid[o|a] a la familia. En Rocaviva todos le deben algo a alguien. Ahora, a usted.")),
                 _dec("rv_rey", "Eres quien manda en Rocaviva. ¿Cómo quieres cobrar?",
                      ("Una renta diaria de la Naviera", "Cada medianoche, para siempre, te llega tu parte del agua y del peaje del río.",
                       "Íñigo firma la orden de pago. Tu nombre aparece en el libro de la Naviera como asesor.", {"renta": 500, "fama": -4}),
                      ("Todo de una vez, en efectivo", "Un maletín y nada más: sin papeles que te aten a nadie.",
                       "Salcedo te da su maletín. Pesa más de lo que parece.", {"dinero": 20000, "fama": -4}))],
             recompensa={"dinero": 3000}),
    ]


# ------------------------------------------------------------------------------------ encargos y vida honrada
def encargos():
    return [
        {"id": "rvs1", "titulo": "La subida a la presa", "capitulo": 68, "contacto": "Paco", "lugar": "rv_carrera_presa", "requiere": ["rv02"],
         "resumen": "Los chavales de Rocaviva corren de noche hasta la presa, y Paco ha apostado por ti.",
         "pasos": [
             D(("Paco", "He apostado doscientos euros a que les ganas a los chavales de la Solana en la subida a la presa. No me hagas quedar mal."),
               ("Paco", "Hasta la presa y vuelta al merendero. Cuidado con la curva del embalse, que hay más de un coche en el fondo.")),
             {"tipo": "carrera", "lugar": "rv_carrera_presa", "puntos": ["rv_casa_guarda", "rv_presa", "rv_santa_olvido", "rv_merendero"], "rivales": 3, "velocidad": 12,
              "texto": "Gana la carrera: pasa por la casa del guarda, la presa y la orilla de Santa Olvido, y llega el primero al merendero."},
             D(("Paco", "¡Doscientos euros! Esta noche invito yo en El Remolcador."))],
         "recompensa": {"dinero": 650}},
        {"id": "rvs2", "titulo": "Truchas para la lonja", "capitulo": 68, "contacto": "Paco", "lugar": "rv_lonja", "requiere": ["rv01"], "vehiculo_libre": True,
         "resumen": "La lonja fluvial necesita que alguien lleve una camioneta de truchas al mercado antes de que abra.",
         "pasos": [
             D(("Paco", "La camioneta de la lonja tiene el frío roto y las truchas no aguantan. Llévala al Mercado de Abastos antes de que abran los puestos."),
               ("Paco", "Rápido, pero sin golpes, que una trucha aplastada no la compra nadie.")),
             {"tipo": "robar", "lugar": "rv_lonja", "modelo": "pickup", "nombre": "la camioneta de la lonja", "abierto": True,
              "texto": "Sube a la camioneta de la lonja, junto a la Lonja fluvial."},
             {"tipo": "entregar", "lugar": "rv_mercado_abastos", "salud_min": 70, "limite": 180,
              "texto": "Lleva la camioneta al Mercado de Abastos en tres minutos y sin golpes."},
             D(("Paco", "A tiempo. Las truchas del Cárcavo, a la venta. Hoy comemos todos."))],
         "recompensa": {"dinero": 300}},
        {"id": "rvh1", "titulo": "Pan para el comedor del Horno", "capitulo": 68, "contacto": "Carmela", "lugar": "rv_comedor", "requiere": ["rv01"], "vehiculo_libre": True,
         "resumen": "Trabajo honrado: el comedor de la Casa del Pueblo se ha quedado sin pan y sin fruta.",
         "pasos": [
             D(("Carmela", "Hoy comen cuarenta jubilados en el comedor y el panadero nos ha fallado. Trae el pan del mercado y la fruta de la estación, que la dejan los del tren."),
               ("Carmela", "Tienes el furgón en la puerta. Y no corras por la cuesta, que se te sale el pan por la ventanilla.")),
             {"tipo": "robar", "lugar": "rv_comedor", "modelo": "rv_furgon", "nombre": "el furgón del comedor", "abierto": True,
              "texto": "Sube al furgón del comedor, que está en la puerta."},
             {"tipo": "ruta", "puntos": ["rv_mercado_abastos", "rv_tren", "rv_comedor"], "limite": 300,
              "texto": "Recoge el pan en el mercado, la fruta en la estación de tren y vuelve al comedor, en cinco minutos."},
             D(("Carmela", "Cuarenta platos llenos. Siéntate, que hoy hay lentejas."))],
         "recompensa": {"dinero": 260}},
        {"id": "rvh2", "titulo": "La campana de Santa Olvido", "capitulo": 68, "contacto": "Telmo", "lugar": "rv_casa_guarda", "requiere": ["rv08"],
         "resumen": "Trabajo honrado: Telmo quiere enseñarte el embalse por dentro y comprobar los testigos de la presa.",
         "pasos": [
             D(("Telmo", "Cada semana hay que mirar los testigos de yeso de las grietas. Si alguno está roto, la grieta se ha movido. Hoy me duelen las rodillas: hazlo tú."),
               ("Telmo", "La presa, la pesquera y la orilla de Santa Olvido. Y si oyes la campana del pueblo ahogado, no te asustes: es el viento en la torre.")),
             {"tipo": "ruta", "puntos": ["rv_presa", "rv_pesquera", "rv_santa_olvido", "rv_casa_guarda"], "limite": 420,
              "texto": "Revisa los testigos de la presa, la pesquera y la orilla de Santa Olvido, y vuelve a la casa del guarda en siete minutos."},
             D(("Telmo", "Todos enteros. Esta semana la presa aguanta. Te invito a un café de puchero, que es lo único que sé hacer bien además de mirar grietas."))],
         "recompensa": {"dinero": 280}},
    ]


# ======================================================================================== lo demás del mod
def bandas():
    return [
        {"id": "rv_canteros", "nombre": CANTEROS, "tipos": ["rv_cantero", "rv_cantero_duro"], "refuerzo": "pandillero_motorizado"},
        {"id": "rv_horno", "nombre": HORNO, "tipos": ["rv_hornero", "pandillero_duro"], "refuerzo": "pandillero_motero"},
        {"id": "rv_riberenos", "nombre": RIBERENOS, "tipos": ["rv_riberenyo", "rv_escolta_naviera"], "refuerzo": "pandillero_motorizado"},
    ]


def tipos_enemigo():
    return [
        {"id": "rv_cantero", "nombre": "Cantero", "arma": "rv_pico", "armas": ["rv_pico", "rv_escopeta_monte", "pistola"], "salud": 75, "punteria": 0.42,
         "frases": ["¡Esta piedra es de los Cantero!", "¡Baja de la sierra mientras puedas!", "¡A por [él|ella], que no salga del Casco!"]},
        {"id": "rv_cantero_duro", "nombre": "Cantero", "arma": "rv_escopeta_monte", "armas": ["rv_escopeta_monte", "rv_pico"], "salud": 90, "punteria": 0.45, "voz": "grave",
         "frases": ["Once nombres. Y el tuyo puede ser el doce.", "Aquí arriba no te oye nadie."]},
        {"id": "rv_hornero", "nombre": "Hornero", "arma": "rv_martillo", "armas": ["rv_martillo", "pistola", "bate"], "salud": 75, "punteria": 0.4,
         "frases": ["¡El Horno no se vende!", "¡Fuera de la colonia!", "¡Que suene la sirena, que hay visita!"]},
        {"id": "rv_riberenyo", "nombre": "Ribereño", "arma": "pistola", "armas": ["pistola", "subfusil", "navaja"], "salud": 70, "punteria": 0.43,
         "frases": ["¡El río es de la Naviera!", "¡Aquí se paga peaje!", "¡Al agua con [él|ella]!"]},
        {"id": "rv_escolta_naviera", "nombre": "Escolta de la Naviera", "arma": "subfusil", "armas": ["subfusil", "pistola"], "salud": 95, "punteria": 0.48,
         "frases": ["Órdenes del señor Ortigosa.", "Nadie pasa a la villa sin cita."]},
    ]


def vehiculos():
    return [
        clon(VEHICULOS, "camion", id="rv_volquete", nombre="Volquete de cantera", vel_max=20, acel=3.8, salud=300, valor=1100, precio=24000, motor="motor_rv_volquete",
             trabajo="camion", desc="Un volquete de caja basculante, gris de polvo de mármol. Lento, duro y ruidoso. Con la tecla J haces transportes entre localidades."),
        clon(VEHICULOS, "furgoneta", id="rv_furgon", nombre="Furgón de la Colonia", vel_max=25, salud=170, valor=700, precio=7800, trabajo="paqueteria",
             desc="Un furgón cuadrado, con más años que la colonia del Horno y pegatinas de huelgas antiguas. Con la tecla J haces el reparto."),
        clon(VEHICULOS, "lujo", id="rv_berlina", nombre="Berlina de la Naviera", vel_max=40, salud=230, valor=4200, precio=52000,
             desc="Una berlina negra y blindada, con un ancla de bronce en el capó. Es el coche de los Ortigosa."),
        clon(VEHICULOS, "cross", id="rv_moto_monte", nombre="Moto de monte", vel_max=34, salud=80, valor=900, precio=5200,
             desc="Una moto ligera de tacos para los caminos de la sierra y las cuestas del Casco Viejo."),
        clon(VEHICULOS, "lancha", id="rv_barcaza", nombre="Barcaza del Cárcavo", vel_max=10, salud=200, valor=1500, precio=14000, trabajo="mensajeria",
             desc="Una barcaza de río, ancha y plana, con un motor que tose. Lleva lo que le eches. Con la tecla J haces mensajería entre muelles."),
    ]


def armas():
    return [
        clon(ARMAS, "machete", id="rv_pico", nombre="Pico de cantero", dano=36, alcance=2.6, cadencia=0.8, precio=70,
             desc="Un pico de punta y corte, con el mango gastado por tres generaciones de canteros."),
        clon(ARMAS, "bate", id="rv_martillo", nombre="Martillo de fragua", dano=34, alcance=2.2, cadencia=0.85, precio=55,
             desc="Un martillo de fragua de los Altos Hornos, de los que se usaban para romper la escoria."),
        clon(ARMAS, "escopeta", id="rv_escopeta_monte", nombre="Escopeta de monte", dano=58, alcance=22, cadencia=1.05, precio=950,
             desc="Una escopeta de dos cañones para el jabalí de la sierra. Pesada, con un tiro que retumba en las canteras."),
    ]


def ferrocarril():
    return [
        {"id": "regional_sierra", "nombre": "Regional de la sierra", "tipo": "pasajeros", "modelo": "regional", "limite": 100,
         "paradas": [{"mapa": "puerto_bravo"}, {"mapa": MAPA, "km": 8, "limite": 90}],
         "salidas": ["6:45", "9:20", "12:10", "15:00", "18:15", "21:30"], "pago_base": 100, "pago_km": 13},
        {"id": "mercancias_rocaviva", "nombre": "Mercancías de Rocaviva al puerto", "tipo": "mercancias", "modelo": "mercancias", "limite": 70,
         "paradas": [{"mapa": MAPA}, {"mapa": "puerto_bravo", "km": 8, "lugar": "emb_puerto", "nombre": "Terminal de mercancías del puerto de Puerto Bravo"}],
         "salidas": ["5:20", "11:40", "17:10", "23:00"], "cargas": ["mármol negro", "áridos", "chatarra de bronce", "madera de castaño"], "pago_base": 170, "pago_km": 16},
    ]


def iglesias():
    return [
        {"id": "virgen_roca", "lugar": "rv_iglesia", "cura": "don Baltasar", "cura_genero": "h", "cura_caracter": "sereno",
         "cura_desc": "Don Baltasar Quintana, el párroco de la colegiata. Hijo de minero, bajito y de voz grave, entierra a los canteros y bautiza a sus nietos desde hace cuarenta años.",
         "abre": 8, "cierra": 20, "misas": ["9:00", "19:30"], "misas_sabado": ["19:30"], "misas_domingo": ["11:00", "13:00"],
         "patron": "la Virgen de la Roca", "fiesta_cada": 28, "fiesta_dia": 12, "fiesta_misa": "12:00", "procesion": "19:00",
         "coro_dia": "viernes", "coro_hora": "20:00", "boda_precio": 500,
         "charla_saludo": ["{cura}: «Pasa, pasa, que en esta casa no se le pregunta a nadie de qué familia es»."],
         "charla_iglesia": ["{cura}: «Esa lápida de la puerta tiene once nombres. Yo enterré a los once sin ataúd: la mina no devolvió a ninguno»."],
         "charla_fe": ["{cura}: «La Virgen de la Roca no hace milagros con el agua: solo con la gente que deja de odiarse»."],
         "charla_vida": ["{cura}: «En Rocaviva todo el mundo le debe algo a alguien. Yo procuro que lo que se deba sea un favor y no una venganza»."],
         "charla_consejo": ["{cura}: «Si alguna vez tienes que elegir entre la verdad y tu familia, ven a verme antes. No te diré qué hacer, pero te escucharé»."]},
    ]


def talleres_mapa():
    return [{"id": "penasco", "lugar": "rv_taller", "especialidad": "general", "jefe": "Fermina Peñasco", "companero": "Andrés", "maquinas": ["elevador", "diagnosis"],
             "clases": ["pequena", "grande"]}]


def rocaviva():
    return {
        "info": {"nombre": "Rocaviva: Deudas de Sangre", "autor": "Puerto Bravo", "version": "1.0", "sin_conexion": True,
                 "descripcion": "Una ciudad nueva en la sierra, al norte de Puerto Bravo: Rocaviva, vieja ciudad minera e industrial junto al embalse de Peñanegra y un puerto "
                                "fluvial en el río Cárcavo. Ocho barrios, tres bandas propias con sus territorios y todo lo que hay en Puerto Bravo: tiendas, bares, hospital, "
                                "comisaría, taller, banco, casas, negocios, trabajos, iglesia, tren, autobús, aeródromo y barco. Una historia de treinta y cinco misiones con voces, "
                                "tres bandos, traiciones y cinco finales. Solo se juega sin conexión."},
        "capitulos": {"62": "Rocaviva: el barquero", "63": "Rocaviva: la presa", "64": "Rocaviva: Los Canteros", "65": "Rocaviva: la Naviera",
                      "66": "Rocaviva: Los del Horno", "67": "Rocaviva: deudas de sangre", "68": "Rocaviva: encargos y vida honrada"},
        "mapas": [mapa()],
        "lugares": lugares_fuera(),
        "misiones": misiones(),
        "armas": armas(),
        "vehiculos": vehiculos(),
        "bandas": bandas(),
        "tipos_enemigo": tipos_enemigo(),
        "lineas_tren": ferrocarril(),
        "iglesias": iglesias(),
        "talleres_mapa": talleres_mapa(),
        "carreras": [
            {"id": "rv_c1", "nombre": "Vuelta a la Escoria", "mapa": MAPA, "premio": 550, "tiempo": 90, "puntos": [[3, 0], [6, 0], [6, 2], [3, 2], [3, 0]]},
            {"id": "rv_c2", "nombre": "Subida al embalse", "mapa": MAPA, "premio": 700, "tiempo": 110, "puntos": [[6, 6], [9, 6], [9, 8], [3, 8], [3, 6], [6, 6]]},
        ],
        "comidas": [{"nombre": "Migas de pastor con uvas", "precio": 9, "salud": 32}, {"nombre": "Trucha del Cárcavo con jamón", "precio": 13, "salud": 40},
                    {"nombre": "Caldereta de cordero de la sierra", "precio": 15, "salud": 50}],
        "peces": [{"nombre": "una trucha del Cárcavo", "valor": 34, "peso": 18, "aguas": ["rio"], "mapas": [MAPA]},
                  {"nombre": "un lucio del embalse", "valor": 52, "peso": 9, "aguas": ["lago"], "mapas": [MAPA]},
                  {"nombre": "una carpa de Peñanegra", "valor": 20, "peso": 22, "aguas": ["lago"], "mapas": [MAPA]}],
        "personajes": [{"id": "rv_jacoba", "nombre": "Jacoba", "apellido": "Peñasco", "genero": "m", "conduccion": 3, "resistencia": 3, "ciudadania": 25,
                        "arma": "rv_pico", "dinero": 220, "botiquines": 1,
                        "desc": "Nieta de canteros de Rocaviva, criada entre volquetes en el taller de su tía. Empieza con la conducción y la resistencia al nivel tres, "
                                "un pico de cantero, doscientos veinte euros y buen nombre entre los vecinos."}],
    }


def escribir(crudo, ruta=ARCHIVO):
    """Completa el transporte, comprueba el mod con el revisor del editor y lo guarda legible. Devuelve (errores, avisos)."""
    import escribir_transporte
    escribir_transporte.completar_mod(crudo)
    from editor import modelo
    mod = modelo.Mod.desde_crudo(crudo)
    if os.path.exists(ruta):
        os.remove(ruta)                          # para que el revisor no lo vea como «otro mod» con los mismos identificadores
    errores, avisos = modelo.comprobar(mod, modelo.Catalogo())
    mod.guardar(ruta, protegido=False)          # en el código fuente queda legible; compilar.bat lo protege
    return errores, avisos


if __name__ == "__main__":
    errores, avisos = escribir(rocaviva())
    print(f"{os.path.relpath(ARCHIVO, RAIZ)}: {len(errores)} errores, {len(avisos)} avisos")
    for e in errores:
        print("   ERROR", e)
    for a in avisos:
        print("   aviso", a)
    sys.exit(1 if errores else 0)
