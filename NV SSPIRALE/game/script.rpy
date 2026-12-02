# ============================================================
# SSPIRALE - Guion principal
# Ren'Py 8.5.3
# ============================================================

# Variables narrativas iniciales.
default confianza = 0
default sospecha_amigo = False
default sospecha_accidente = False
default pista_maleta = False
default pista_recibo = False
default pista_foto = False
default pista_pasaportes = False
default pista_itinerario = False
default pista_nota = False
default pista_articulo = False
default pistas = 0
default maleta_explorada = []
default deduccion_maleta = False
default tablero_evidencias = None
default resultado_deduccion = ""
default recuerdo_desbloqueado = False
default name_p = "Blair"

# Registro básico para la galería.
default personajes = {
    "kalet": {
        "conocido": False,
        "foto": "kalet_escena1",
        "nombre": "Kalet",
        "info": "Tu mejor amigo y vecino."
    },
}

# Personajes.
define ju = Character("[name_p]", color="#91b7ff")
define amigo = Character("Kalet")
define sombra = Character("??", color="#653489")
define enfermera = Character("Enfermera", color="#284692")

# Alias de sprites existentes para que las órdenes show/hide sean consistentes.
image amigo = "images/kalet_escena1.png"
image enfermera = "images/enfermera1.png"
image black_room = "images/fondoblack.png"

# Fondos provisionales: el ZIP no contiene todavía ilustraciones para estos
# escenarios. Se sustituyen fácilmente cuando estén terminados los fondos.
image bg_auto = "images/bg_automovil.png"
image bg_street = "images/bg_calle.png"
image room = "images/bg_habitacion.png"

transform mareado:
    blur 8
    xoffset 0
    linear 1.0 xoffset 8
    linear 1.0 xoffset -8
    repeat


label start:

    play music "audio/sspirale_theme.ogg" loop fadein 1.5

    $ personajes["kalet"]["conocido"] = False

    scene black
    with fade
    centered "Bienvenido" with dissolve
    pause 1.0
    centered "Antes de comenzar, creemos tu personaje." with dissolve
    pause 1.0

    centered "Primero, elige el género de tu personaje." with dissolve
    pause 0.5
    call genero

    centered "Perfecto." with dissolve
    pause 0.8
    centered "Ahora, ¿cómo te llamas?" with dissolve
    pause 0.5
    $ name_p = renpy.input("Ingresa tu nombre:").strip()
    if not name_p:
        $ name_p = "Blair"

    centered "Bienvenid[ 'o' if genero == 'masculino' else 'a'], [name_p]." with dissolve
    pause 1.0

    centered "Tu historia comienza ahora..." with dissolve
    show screen hud
    jump inicio


label inicio:

    scene black
    with fade

    centered "{size=+12}Hay cosas en la vida que resultan difíciles de entender{/size}"
    centered "{size=+12}porque ni nosotros mismos nos entendemos aún{/size}"
    centered "{size=+12}Sobre todo, cuando no sabemos que nuestra vida ha sido construida por alguien más{/size}"
    centered "{size=+12}como una red{/size}"
    centered "{size=+12}Y algunas redes comienzan a construirse mucho antes de que notes que estás atrapado{/size}"
    centered "{size=+12}Para cuando nos damos cuenta, ya no podemos huir{/size}"

    pause 2.0
    centered "{size=+8}A menos que estemos listos para enfrentar el pasado{/size}"
    pause 3.0

    scene black
    with fade
    jump introduccion


# INTRODUCCIÓN: pesadilla y despertar.

label introduccion:

    # Ambiente de parálisis: entra suavemente y acompaña toda la pesadilla.
    scene black_room
    with fade
    play sound "audio/sleep_paralysis.ogg" fadein 3.0

    "No puedo moverme."
    "¿En dónde estoy?"

    scene sombra
    with dissolve

    sombra "                      "
    pause 0.5
    sombra "                          "
    pause 0.5
    sombra "                          "
    ju "¿Qué eres?"

    # El ambiente se desvanece, sin cortarse de golpe.
    stop sound fadeout 2.8
    pause 0.35

    jump bg_darkhospital


label bg_darkhospital:

    # Despertar: los ojos se abren gradualmente desde una rendija de luz.
    scene hospital_dia
    with ImageDissolve("images/eye_open_mask.png", 1.7, ramplen=255)

    "???"
    "Es la misma camilla, la misma habitación."
    ju "Agh..."
    "¿Qué fue eso?"
    "Creo que fue una pesadilla."

    show enfermera3 at left
    enfermera "Buenos días, ['joven' if genero == 'masculino' else 'señorita']. Qué bueno que despierta."
    ju "Disculpe... no sé qué hago aquí. No puedo recordar nada y me duele la cabeza."

    hide enfermera3
    show enfermera1
    enfermera "Sufrió una caída bastante fuerte."
    hide enfermera1
    show enfermera2
    enfermera "Tranquil['o' if genero == 'masculino' else 'a'], con el tiempo tal vez logre recordar algunas cosas."
    hide enfermera2
    show enfermera3
    ju "N-no entiendo. ¿Qué debo recordar?"
    hide enfermera3
    show enfermera2
    enfermera "Tenga paciencia. No es bueno forzar la mente."
    hide enfermera2
    show enfermera3
    enfermera "Alguien estuvo esperando toda la noche a que recobrara la conciencia."
    menu:
        "¿Cuánto tiempo llevo aquí?":
            ju "¿Puede decirme cuánto tiempo llevo aquí?"
            enfermera "Varios días. Es mejor que el doctor le explique los detalles cuando venga."
        "¿Por qué me duele tanto la cabeza?":
            ju "¿Es normal que me duela tanto la cabeza?"
            enfermera "Después de una caída puede haber molestias. Si el dolor aumenta, avísenos de inmediato."
        "¿Quién estuvo esperando?":
            ju "¿Quién estuvo esperando?"
            enfermera "Alguien cercano a usted. No quisiera adelantarme; podrá verlo en un momento."
    enfermera "Ahora vuelvo. Iré a avisarle que está despiert[ 'o' if genero == 'masculino' else 'a']."
    hide enfermera3

    ju "¡E-espere!"
    ju "¿Por qué..."
    ju "...no puedo recordar nada?"

    pause 1.0

    # Kalet aparece. La protagonista siente una incomodidad que no sabe explicar.
    scene hospital_dia
    with fade
    show kaletenfermera
    pause 2.0

    "¿Kalet?"
    "..."

    enfermera "Por favor, sea cuidadoso. Aún está en shock. Hablaré con el doctor para que l['o' if genero == 'masculino' else 'a'] dé de alta."
    amigo "Muchas gracias."
    $ personajes["kalet"]["conocido"] = True

    enfermera "Los dejo solos. Con permiso."
    hide kaletenfermera
 
    show kalet_escena1 at left with fade
    amigo "¿Cómo te sientes?"
    ju "¿Qué fue lo que pasó?"
    amigo "..."
    amigo "¿En serio no recuerdas nada?"
    ju "No..."
    ju "No entiendo qué está pasando. ¡Por favor, dime qué está pasando!"
    amigo "Llevabas días muy alterad['o' if genero == 'masculino' else 'a']. Me pediste que fuera a verte y terminamos discutiendo."
    amigo "Después te caíste por las escaleras. No logré sujetarte y te golpeaste la cabeza."
    amigo "Has estado aquí varios días. Los médicos dijeron que necesitabas reposo y que no debíamos presionarte para recordar."
    amigo "Perdón. Todavía me cuesta pensar que pude haber evitado que pasara."
    ju "¿Varios días...? ¿Por qué discutimos?"
    amigo "No quiero confundirte con detalles ahora. Lo importante es que ya despertaste."
    ju "No recuerdo nada, pero gracias por esperar. Seguro ni siquiera dormiste bien."

    ju "¿Mis padres saben que estoy aquí?"
    amigo "No he podido hablar con ellos."
    ju "¿Cómo que no? ¿No estaban en casa?"
    amigo "Cuando fui a buscarte, no los encontré. Pensé que quizá habían salido."
    ju "Pero... llevan días sin contestar. ¿Y si les pasó algo?"
    amigo "No saquemos conclusiones. Primero tienes que recuperarte."
    ju "¿Sabes dónde está mi teléfono?"
    amigo "Probablemente lo dejaste en casa. En cuanto te den el alta, te llevaré. ¿De acuerdo?"
    ju "Está bien."

    pause 1.0

    # ESCENA DEL AUTOMÓVIL: integrada desde el borrador de Twine.
    scene bg_auto
    with fade


    ju "¿Cuánto tiempo llevo sin estar en casa?"
    amigo "Unos días. Te llevo de vuelta para que puedas descansar."
    ju "¿Y mis padres?"
    amigo "No lo sé. Quizá regresen pronto."
    ju "¿Era por aquí?"
    amigo "Sí, es tu ruta normal. ¿Te acuerdas de cuando nos quedamos atorados en el estacionamiento de la escuela? Tardamos unas dos horas en salir de ahí."
    ju "No lo recuerdo."
    amigo "Está bien, es normal."
    ju "...¿Por qué siento que debería recordar algo más?"
    amigo "Tuviste un golpe fuerte. No tienes que resolverlo todo hoy."
    ju "¿Y si hay algo importante que olvidé?"
    amigo "Entonces lo recordaremos poco a poco."
    amigo "El doctor dijo que es normal. Ya te acordarás."
    ju "Kalet..."
    amigo "No te preocupes por eso ahora. Si sigues tu rutina de siempre, será más fácil recordar todo."
    ju "Préstame tu teléfono. Quiero llamar a mis padres."
    amigo "Claro. ¿Recuerdas sus números?"

    ju "..."
    ju "¿Dónde está mi teléfono?"
    amigo "Seguro lo dejaste en casa. Necesitas descansar."

    menu:
        "¡Lo que necesito es mi teléfono!":
            $ confianza -= 1
            $ sospecha_amigo = True
            ju "No quiero seguir esperando. Necesito hablar con ellos."
            amigo "Lo entiendo. En cuanto lleguemos, buscamos tu teléfono."
            ju "Y si no está ahí, buscaré otra forma de localizarlos."
        "Sólo me gustaría hablar con ellos.":
            ju "No recuerdo qué pasó, pero quiero saber si están bien."
            amigo "Lo sé. Primero vamos a casa y buscamos tu teléfono."
            ju "No me gusta que todo el mundo me diga que espere."
        "Perdón, todo esto es demasiado para mí.":
            $ confianza += 1
            amigo "No tienes que disculparte. Has pasado por mucho."
            ju "Solo quiero que las cosas vuelvan a tener sentido."

    # LLEGADA A CASA.
    scene bg_street
    with fade

    "El doctor dijo que debía guardar reposo. Al parecer tuve una contusión."
    "Pero mis dolores de cabeza continúan."

    amigo "Necesitas guardar reposo por un tiempo. No te sobreesfuerces."
    pause 1.0

    ju "Pensé que mis padres estarían aquí."
    amigo "Tal vez sea por el trabajo. No te preocupes, ve a descansar."

    menu:
        "No me siento bien. No creo que pueda descansar.":
            $ confianza += 1
            amigo "Ve a recostarte. Te llevaré el medicamento."
            jump escena_telefono

        "Tal vez tengas razón.":
            amigo "Sí, así que ve a descansar."
            amigo "¿Quieres que lleve el medicamento a tu habitación?"
            menu:
                "Está bien, intentaré dormir.":
                    $ confianza += 1
                    jump escena_telefono

                "No, ya has hecho mucho. Lo tomaré ahora.":
                    $ confianza -= 1
                    amigo "Como quieras. Está en la mesa."
                    hide amigo
                    call screen pomo_interactivo
                    "Agh... Espero que con esto deje de dolerme la cabeza."
                    jump escena_telefono

        "Necesito llamar a mis padres.":
            $ sospecha_amigo = True
            amigo "[name_p], e-espera. Necesitas tomar tus medicamentos."
            ju "Lo encontré."

            camera:
                xoffset 0
                yoffset 0
                linear 0.05 xoffset 15
                linear 0.05 xoffset -15
                linear 0.05 yoffset 15
                linear 0.05 yoffset -15
                linear 0.05 xoffset 15
                linear 0.05 xoffset -15
                linear 0.05 yoffset 15
                linear 0.05 yoffset -15
                linear 0.05 xoffset 0
                linear 0.05 yoffset 0

            show bg_street at mareado
            "¡AGHH!"
            amigo "¡Tranquil['o' if genero == 'masculino' else 'a']! Iré por el medicamento."
            pause 2.0
            "¿Qué es esto? ¿Por qué me duele tanto de repente?"
            scene bg_street
            amigo "Necesitas descansar. Puedes llamarlos después. Ahora solo te harás daño."
            ju "..."
            ju "Está bien. Iré a mi habitación."
            jump escena_telefono


label escena_telefono:
    amigo "¿Quieres que me quede?"

    menu:
        "No, estaré bien.":
            $ confianza -= 1
            $ sospecha_amigo = True
            amigo "De todos modos, llámame si necesitas algo más, ¿okay?"
            ju "Está bien."
            hide amigo

        "Está bien.":
            $ confianza += 1
            amigo "Bien, dormiré en el sofá. Estaré aquí por si me necesitas."
            ju "Gracias."
            hide amigo

        "No quiero ser una molestia.":
            $ confianza += 2
            amigo "No lo eres. Estaré para apoyarte, como siempre."
            ju "..."
            amigo "Ve a dormir. Debes de estar exhaust['o' if genero == 'masculino' else 'a']."
            ju "Está bien, y gracias por todo lo de hoy."
            amigo "No te preocupes. Es lo que hacen los amigos."
            hide amigo

    jump scene_room


label scene_room:

    scene room
    with fade

    "Qué extraño se siente estar aquí."
    ju "Sólo fue un mal día."

    camera:
        xoffset 0
        yoffset 0
        linear 0.05 xoffset 15
        linear 0.05 xoffset -15
        linear 0.05 yoffset 15
        linear 0.05 yoffset -15
        linear 0.05 xoffset 15
        linear 0.05 xoffset -15
        linear 0.05 yoffset 15
        linear 0.05 yoffset -15
        linear 0.05 xoffset 0
        linear 0.05 yoffset 0

    "¡Ugh!"
    pause 1.0
    "¿Acabo de tropezar con algo?"
    ju "¿Una maleta? ¿Qué hace una maleta en mi habitación?"

    show room at mareado
    "Agh… Me duele la cabeza. No sé qué me está pasando."
    scene room

    "¿Por qué rayos hay una maleta en mi habitación?"
    $ pista_maleta = True

    centered "{i}Fin del capítulo 1{/i}" with dissolve
    pause 1.5
    centered "{size=+8}CAPÍTULO 2{/size}" with dissolve
    centered "{i}Lo que dejamos atrás{/i}" with dissolve
    pause 1.0
    jump capitulo2


# ============================================================
# CAPÍTULO 2: exploración de la maleta y primer puzzle
# ============================================================

label capitulo2:

    scene room
    with fade
    "No sé cuánto tiempo llevo mirando la maleta."
    "Una parte de mí quiere abrirla de inmediato. La otra preferiría fingir que no está aquí."
    ju "No recuerdo haberla preparado..."
    "Me agacho con cuidado. El movimiento hace que la habitación dé un pequeño giro."
    ju "Despacio. No voy a terminar otra vez en el hospital por una maleta."

    "Antes de abrirla, debería revisar si hay algo que me resulte familiar."
    call explorar_maleta

    if pista_pasaportes and pista_itinerario and pista_nota:
        jump puzzle_maleta
    else:
        "No he conseguido revisar todo. Algo me dice que todavía hay una pieza que no he examinado."
        jump cierre_capitulo2


label explorar_maleta:
    while len(maleta_explorada) < 3:
        call screen maleta_exploracion
        $ seleccion = _return

        if seleccion == "pasaportes" and not pista_pasaportes:
            $ pista_pasaportes = True
            $ pistas += 1
            $ maleta_explorada.append("pasaportes")
            "En el compartimento principal encuentro dos pasaportes."
            "Los nombres de mis padres aparecen en las cubiertas. Los abro, pero las páginas parecen moverse ante mis ojos."
            ju "¿Por qué estaban aquí?"
            "No recuerdo que me hubieran dicho que iban a viajar."
            "Me obligo a dejarlos exactamente donde estaban."

        elif seleccion == "itinerario" and not pista_itinerario:
            $ pista_itinerario = True
            $ pistas += 1
            $ maleta_explorada.append("itinerario")
            "Debajo de una prenda hay un papel doblado varias veces. Parece un itinerario o una reserva."
            "La tinta está ligeramente corrida y no consigo distinguir todos los datos."
            ju "Esto tuvo que prepararse antes de que yo llegara al hospital... ¿pero cuándo?"
            "Guardo el papel en el escritorio para revisarlo con más calma."

        elif seleccion == "nota" and not pista_nota:
            $ pista_nota = True
            $ pistas += 1
            $ maleta_explorada.append("nota")
            "En un bolsillo lateral encuentro una nota pequeña, doblada por la mitad."
            "No tiene firma. Solo alcanzo a leer una frase: «No olvides llevar lo que dejamos pendiente»."
            ju "¿Qué se supone que significa eso?"
            "La letra me resulta extrañamente familiar, aunque no logro reconocerla."


    return


label puzzle_maleta:
    scene room
    with dissolve
    "Coloco los tres hallazgos sobre la cama: los pasaportes, el itinerario y la nota."
    "No parecen pertenecer a momentos distintos. Todo estaba preparado para que alguien se marchara."
    "Pero hay algo que no encaja."
    ju "Si mis padres pensaban viajar, ¿por qué nadie me lo dijo?"

    # La matriz 2x2 organiza las tres evidencias disponibles.
    # La cuarta celda queda vacía para mostrar que el tablero tiene cuatro posiciones.
    $ tablero_evidencias = MatrizEvidencias([["pasaportes", "itinerario"], ["nota", None]])
    "Intento ordenar las piezas. ¿Cuál de estos objetos puede ayudarme a comprobar que la maleta fue preparada antes de mi accidente?"
    call screen deduccion_maleta
    $ posicion = _return
    $ respuesta = tablero_evidencias.obtener(posicion[0], posicion[1])

    # El árbol binario procesa la elección y produce una conclusión.
    $ arbol_maleta = ArbolDeduccion(NodoDecision("¿La evidencia contiene una fecha comprobable?", "itinerario", NodoDecision("Conclusión", resultado="preparativos_confirmados"), NodoDecision("¿Confirma la identidad de quienes prepararon el viaje?", "pasaportes", NodoDecision("Conclusión", resultado="identidad_confirmada"), NodoDecision("Conclusión", resultado="nota_insuficiente"))))
    $ resultado_deduccion = arbol_maleta.evaluar(respuesta)

    if resultado_deduccion == "preparativos_confirmados":
        $ deduccion_maleta = True
        $ recuerdo_desbloqueado = True
        "El itinerario. Tiene datos concretos y una fecha. Es lo único que puedo contrastar con otros documentos."
        ju "No demuestra por qué se fueron... pero sí que esto no se preparó hoy."
        "Al tocar el papel, un recuerdo breve cruza mi mente: una conversación interrumpida, una puerta abierta y la sensación de que tenía prisa."
        "No consigo ver los rostros. El recuerdo se desvanece antes de que pueda sujetarlo."
        $ pistas += 1
        "{i}Pista añadida: preparativos anteriores al accidente.{/i}"
    elif resultado_deduccion == "identidad_confirmada":
        "Los pasaportes confirman que los documentos pertenecen a mis padres, pero no indican cuándo prepararon el viaje."
        ju "Necesito comparar esa información con el itinerario."
        $ deduccion_maleta = True
        $ recuerdo_desbloqueado = True
        $ pistas += 1
        "{i}Pista añadida: preparativos anteriores al accidente.{/i}"
    else:
        "La nota parece importante, pero por sí sola no contiene una fecha ni confirma quién la escribió."
        ju "Tendré que contrastarla con los otros objetos."
        $ deduccion_maleta = True
        $ recuerdo_desbloqueado = True
        $ pistas += 1
        "{i}Pista añadida: preparativos anteriores al accidente.{/i}"

    "Mi teléfono sigue sin aparecer. Si quiero saber qué ocurrió, tendré que buscar información por mi cuenta."
    "Pero antes necesito pensar con claridad."
    jump investigar_articulo


label investigar_articulo:
    scene room
    with fade
    "En el escritorio hay una computadora. No recuerdo cuándo fue la última vez que la usé."
    "La enciendo y abro el navegador. La sesión sigue iniciada."
    ju "Si mis padres están fuera, quizá dejaron algún correo o una búsqueda abierta."
    "No encuentro mensajes recientes, pero una búsqueda guardada llama mi atención."
    "El título menciona un accidente automovilístico y el apellido Magnien."
    ju "No..."
    "Abro la noticia. El artículo informa que un vehículo se salió de la carretera y cayó al agua. Las autoridades confirmaron la muerte de sus dos ocupantes: mis padres."
    "Debajo del titular aparece una fotografía del lugar del accidente. No hay nada que pueda reconocer con claridad, pero los nombres son suficientes."
    ju "No puede ser..."
    "Me quedo inmóvil. La noticia tiene varios días. La fecha coincide con el periodo que no consigo recordar."
    $ pista_articulo = True
    $ pistas += 1
    "{i}Pista añadida: noticia del accidente de los Magnien.{/i}"

    "El artículo está firmado por una periodista que suele investigar sucesos extraños y casos que no terminan de encajar."
    "¿Qué debería revisar primero?"
    call screen deduccion_articulo
    $ detalle = _return

    # Segundo uso del árbol binario: ordenar el razonamiento sobre la noticia.
    $ arbol_articulo = ArbolDeduccion(NodoDecision("¿El dato permite relacionar cronológicamente la noticia con tu ingreso?", "fecha", NodoDecision("Conclusión", resultado="cronologia_confirmada"), NodoDecision("¿El dato confirma la identidad de las víctimas?", "nombres", NodoDecision("Conclusión", resultado="identidad_confirmada"), NodoDecision("Conclusión", resultado="lugar_sin_verificar"))))
    $ resultado_deduccion = arbol_articulo.evaluar(detalle)

    if resultado_deduccion == "cronologia_confirmada":
        "La fecha. Es lo que puedo comparar con los días que pasé en el hospital."
        ju "El accidente ocurrió antes de que despertara... y yo no recuerdo nada de esos días."
    elif resultado_deduccion == "identidad_confirmada":
        "Los nombres confirman que se trata de mis padres. Pero eso no me dice cuándo ocurrió."
        "Vuelvo a mirar la fecha del artículo."
    else:
        "El lugar aparece en la noticia, pero no tengo forma de comprobarlo ahora."
        "Vuelvo a mirar la fecha del artículo."

    "Hay un enlace al perfil de la periodista y a otros casos que ha investigado."
    "Podría escribirle, pero no sé qué decirle. Apenas puedo ordenar mis propios recuerdos."
    menu:
        "Guardar el artículo para revisarlo después.":
            ju "Primero necesito entender qué pasó. No puedo depender de lo que otros me cuenten."
        "Buscar más noticias sobre el accidente.":
            $ sospecha_accidente = True
            ju "Si hubo algo extraño, quizá alguien más lo notó."
            "Anoto el nombre de la periodista y guardo el enlace."
        "Cerrar la computadora. No puedo seguir ahora.":
            ju "Necesito respirar. Si sigo leyendo, voy a terminar haciéndome más preguntas."

    jump cierre_capitulo2


label cierre_capitulo2:
    scene room
    with fade
    if sospecha_amigo:
        "No puedo explicar por qué, pero hay cosas de lo que Kalet me contó que no dejan de dar vueltas en mi cabeza."
    else:
        "Kalet ha estado ayudándome desde que desperté. Aun así, no puedo evitar preguntarme qué estoy olvidando."

    if pista_pasaportes:
        "Los pasaportes siguen sobre la cama. No voy a olvidarme de ellos."
    if pista_itinerario:
        "El itinerario podría ayudarme a reconstruir los días que no recuerdo."
    if pista_nota:
        "La frase de la nota se repite en mi cabeza: «lo que dejamos pendiente»."
    if pista_articulo:
        "La noticia sigue abierta en la computadora. Mis padres murieron en un accidente hace varios días."
    if sospecha_accidente:
        "El nombre de la periodista quedó anotado junto al enlace. Tal vez pueda ayudarme a entender lo que no encaja."

    ju "Mañana voy a buscar mi teléfono. Y voy a averiguar qué pasó con mis padres."
    centered "{i}Fin del episodio 1{/i}" with dissolve
    return
