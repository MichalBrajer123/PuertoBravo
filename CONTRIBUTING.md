# Cómo colaborar con Puerto Bravo

Gracias por querer ayudar. No hace falta saber programar: lo que más falta hace ahora mismo es sonido.

## Sonidos: la ayuda más valiosa

Los sonidos del juego son muy mejorables, y es lo que más se nota en un juego que solo se oye. Puedes ayudar de tres maneras:

- Un sonido suelto: sustituye el archivo en `data\sonidos\por_defecto` y cuéntanos cuál has cambiado.
- Un pack completo o parcial: una carpeta dentro de `data\sonidos` con los sonidos que quieras cambiar. Los que no pongas suenan con los de serie.
- Decirnos qué sonidos molestan, confunden o no se distinguen.

La guía `data\docs\cambiar_sonidos_es.html` (en inglés, `cambiar_sonidos_en.html`) describe los 549 sonidos uno por uno, por grupos, y explica cómo se prepara cada tipo y cómo se arma un pack con su `pack.json`. Dos cosas importantes:

- Los efectos se pasan a mono, porque es el juego quien los coloca alrededor del jugador. Los ambientes (`amb_...`) y la lluvia se quedan en estéreo.
- Solo podemos incluir sonidos que se puedan repartir libremente: grabados por ti, de dominio público o con licencia CC0. Dinos de dónde sale cada uno.

## Voces

Cualquier misión puede sonar con voces grabadas. El editor de mods escribe el guion con Control G: cada frase, quién la dice y el nombre que debe tener su archivo. Graba con tu voz o con voces sintéticas que tengas permiso para usar. No se aceptan voces clonadas de personas reales ni sacadas de otros juegos o películas.

## Mods

Con `EditorMods.exe` se crean lugares, misiones, vehículos, armas y localidades enteras sin programar. Tiene que ser contenido original: no se aceptan mods que copien mapas, personajes, nombres o misiones de otros juegos.

## Avisar de un fallo

Abre una incidencia y adjunta la carpeta de la sesión en la que falló, comprimida. Está en `data\logs`, una por sesión, y no contiene datos personales. Si notas algo raro jugando, pulsa F12 para dejar una marca en el registro.

## Código

- Python 3.15. `entorno.bat` crea el entorno y `probar.bat` (o `python -m pytest pruebas`) pasa las pruebas, que deben seguir pasando todas.
- La accesibilidad es el requisito: todo lo nuevo se dice en voz alta, tiene su sonido y funciona solo con teclado.
- Todo lo que cambie para el jugador se anota en las novedades (`data\docs\novedades_es.html` y `novedades_en.html`) y en el manual, en sus cinco idiomas.
- Todo texto que se dice o se ve pasa por `tr()` y se traduce a todos los idiomas del juego; el README explica cómo (`herramientas/i18n/extraer.py`, `correcciones.json` y `fusionar.py`). El contenido (números, frases, listas) va en los JSON de `data/datos`, editable con el editor de mods; las mecánicas, en el código.
- El juego tiene protagonistas hombres y mujeres: lo que añadas tiene que valer igual para los dos (textos con las marcas `[o|a]`, servicios, personajes y escenas).
- Lo que maneje datos del jugador no debe llegar al registro: usa `registro.privado()` o `registro.ocultar()`.
- Cada opción nueva va en su sección de Opciones con su ayuda F1. Si solo tiene efecto según otra opción, ponle `depende=` (por ejemplo `si_no("policia_guia", ..., depende="oficio_policia")`, o `depende=D("aguante_correr", cuando=lambda c: c["aguante_correr"] != "sin")`): no se verá mientras no sirva, y la ayuda de las dos lo dirá sola. Si cambia las reglas del juego, añádela también a `FOTO` en `juego/opciones_dep.py`. Lo explica el README, en «Opciones que dependen de otra».
- El README explica la estructura, la compilación y la publicación.

## Trucos

El sistema de trucos (1.8.2) está pensado para crecer con PR pequeñas: un truco, su entrada en los datos, su enganche, su traducción y su prueba. Cómo está hecho y cómo añadir uno: `docs/trucos_para_colaboradores.md` (en inglés, `docs/trucos_for_contributors.md`).

## Qué falta

En `README.md` y en las incidencias abiertas está lo pendiente. Lo más valioso ahora: sonido, revisar y mejorar las traducciones (inglés, portugués de Brasil, ruso, vietnamita y polaco) o traer un idioma nuevo, y jugar en línea sin abrir puertos.
