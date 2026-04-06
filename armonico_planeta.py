"""
ANÁLISIS ARMÓNICO DE UN ÚNICO PLANETA
=======================================
Basado en el método de John Addey / David Hamblin
Implementación: Hernán Ariel Méndez / GEA

Uso:
  python armonico_planeta.py

El script pide UN único planeta y genera para cada armónico A1–A12:
  1. Posición exacta en ese armónico (signo y grado)
  2. Eje de oscilación (qué signos recorre el planeta al multiplicar)
  3. Interpretación breve y precisa del planeta en ese armónico
  4. Resumen: los 3 armónicos más significativos para ese planeta
"""

import math
import sys

# ─────────────────────────────────────────────
# CONSTANTES
# ─────────────────────────────────────────────

SIGNOS = {
    "aries":        0,
    "tauro":       30,
    "geminis":     60,
    "géminis":     60,
    "cancer":      90,
    "cáncer":      90,
    "leo":        120,
    "virgo":      150,
    "libra":      180,
    "escorpio":   210,
    "sagitario":  240,
    "capricornio":270,
    "acuario":    300,
    "piscis":     330,
}

GRADOS_A_SIGNO = [
    (  0,  30, "Aries"),
    ( 30,  60, "Tauro"),
    ( 60,  90, "Géminis"),
    ( 90, 120, "Cáncer"),
    (120, 150, "Leo"),
    (150, 180, "Virgo"),
    (180, 210, "Libra"),
    (210, 240, "Escorpio"),
    (240, 270, "Sagitario"),
    (270, 300, "Capricornio"),
    (300, 330, "Acuario"),
    (330, 360, "Piscis"),
]

ARQUETIPOS = {
    1:  "El Ser completo · La carta entera",
    2:  "La Sombra · La polaridad yo–otro",
    3:  "El Niño divino · El juego creativo",
    4:  "El Héroe · La fricción con la materia",
    5:  "El Sí-mismo creativo · La voluntad",
    6:  "El Servidor · El ritmo del cuerpo",
    7:  "Lo Numinoso · El destino irracional",
    8:  "La Transformación · La crisis fértil",
    9:  "El Viejo Sabio · La integración",
    10: "El Senex · La estructura social",
    11: "El Visionario · Lo colectivo",
    12: "El Océano · La disolución",
}

NOMBRE_ASPECTOS = {
    1:  "conjunción (0°) — la posición natal misma",
    2:  "oposición (180°)",
    3:  "trígono (120°) / sextil (60°)",
    4:  "cuadratura (90°)",
    5:  "quintil (72°) / biquintil (144°)",
    6:  "sextil (60°)",
    7:  "séptil (51°25') / biséptil / triséptil",
    8:  "semicuadratura (45°)",
    9:  "nonágono (40°)",
    10: "decil (36°)",
    11: "undécil (32°43')",
    12: "semisextil (30°)",
}

# Interpretaciones por planeta × armónico
# Estructura: INTERP[nombre_planeta][n] = texto
# Nombre se normaliza a minúsculas sin tildes

INTERP = {
    "sol": {
        1:  "Tu identidad tal como fue recibida: el tema central de vida que el alma eligió encarnar. El Sol natal es la semilla; A1 muestra el campo completo.",
        2:  "El eje de polaridad donde el ego se define por contraste. Tu Sol oscila entre dos signos opuestos: la tensión entre ellos es el motor de tu autoconocimiento. La integración de ese eje es la tarea central.",
        3:  "El Sol en A3 revela cómo tu identidad se expresa con ligereza y juego. La creatividad espontánea, el don de conectar ideas, la chispa que encanta sin esfuerzo.",
        4:  "El Sol bajo la cuadratura: identidad en fricción con la materia. Aquí el ego se forja en el conflicto, en el esfuerzo sostenido. El signo de A4 dice en qué terreno ese forjado ocurre.",
        5:  "La voluntad creativa en su frecuencia más pura. El Sol en A5 habla de la firma personal, del estilo inconfundible, del modo en que tu luz imprime su sello sobre el mundo.",
        6:  "El Sol al servicio: cómo tu identidad se expresa a través del trabajo cotidiano, del cuerpo, del ritmo. El signo de A6 señala el modo en que la vitalidad se integra a la rutina.",
        7:  "El Sol en el séptil: territorio del destino, lo que ocurre sin planificación. Aquí la identidad encuentra su camino irracional, las sincronías, los encuentros que parecen enviados.",
        8:  "El Sol en transformación. A8 revela el punto donde el ego muere y renace. El signo de A8 dice en qué zona de la vida esa crisis es más fértil y regeneradora.",
        9:  "El Sol en A9 toca la integración filosófica: el sentido, la búsqueda de verdad, la identidad que se expande hacia lo universal. El saber que da forma al propósito.",
        10: "El Sol bajo la estructura social. A10 revela cómo tu identidad se proyecta en el mundo público, en la carrera, en la huella institucional que dejas.",
        11: "El Sol en lo colectivo: la visión, la utopía, el lugar donde tu identidad sirve a algo más grande. Comunidades, causas, el futuro como horizonte.",
        12: "El Sol en disolución. A12 señala la zona donde el ego se disuelve voluntariamente — la espiritualidad, el retiro, lo que trasciende la personalidad individual.",
    },
    "luna": {
        1:  "El cuerpo emocional en su expresión natal: el modo primario de sentir, de necesitar, de ser nutricio. La Luna A1 es el patrón de apego fundacional.",
        2:  "La Luna en polaridad: las necesidades emocionales se definen por contraste. Oscila entre dos signos opuestos; la integración de ese eje determina la madurez emocional.",
        3:  "La Luna en A3 habla de la mente emocional: cómo los sentimientos se vuelven palabras, cómo la memoria afectiva alimenta la curiosidad y la comunicación.",
        4:  "La Luna en A4 profundiza en el origen: la madre arquetípica, el hogar interior, las raíces emocionales más antiguas. El signo de A4 describe la textura de ese suelo.",
        5:  "La Luna creativa: cómo las emociones se expresan con arte, romance, juego. El signo de A5 revela el estilo emocional cuando el alma se permite brillar.",
        6:  "La Luna en el cuerpo: los hábitos emocionales que se expresan somáticamente. Cómo el estado interior afecta la salud, la alimentación, los ritmos cotidianos.",
        7:  "La Luna séptil: el destino emocional, los encuentros que transforman sin que uno los haya buscado. Las relaciones que llegan como revelación.",
        8:  "La Luna en transformación: las emociones que mueren y renacen, los duelos, la intimidad profunda. El signo de A8 dice dónde el alma aprende a soltar.",
        9:  "La Luna en búsqueda de sentido: las emociones que necesitan comprender, que no se conforman con sentir sino que quieren saber por qué sienten.",
        10: "La Luna en lo público: la necesidad de reconocimiento, la madre proyectada en la carrera. Cómo el mundo emocional se estructura hacia afuera.",
        11: "La Luna en lo colectivo: la sensibilidad que se sintoniza con el grupo, la empatía hacia lo social, la necesidad de pertenecer a una tribu con visión.",
        12: "La Luna en disolución: la profunda porosidad emocional, la mística, el mar del inconsciente. La necesidad de soledad y contacto con lo invisible.",
    },
    "mercurio": {
        1:  "La mente tal como fue configurada: el estilo nativo de pensar, percibir y comunicar. La firma intelectual básica del alma.",
        2:  "Mercurio en polaridad: la mente que aprende a través del diálogo y la contradicción. El signo opuesto al natal completa el modo de razonar.",
        3:  "Mercurio en su armónico propio: aquí la mente está en casa. A3 amplifica la curiosidad, la fluidez verbal, la capacidad de conectar.",
        4:  "La mente bajo esfuerzo: Mercurio en A4 habla del pensamiento que se construye con trabajo, de la concentración necesaria, del aprendizaje a través de la estructura.",
        5:  "La mente creativa: Mercurio en A5 revela el estilo de pensamiento original, el juego intelectual, la capacidad de generar ideas propias.",
        6:  "Mercurio en el ritmo cotidiano: cómo la mente organiza la vida práctica, el detalle, el análisis aplicado al trabajo y al cuerpo.",
        7:  "La mente en el séptil: ideas que llegan de modo inesperado, intuiciones, el pensamiento que trasciende la lógica ordinaria.",
        8:  "Mercurio en transformación: la mente que investiga lo oculto, que no teme el abismo. El signo de A8 señala en qué zona la inteligencia se profundiza por crisis.",
        9:  "La mente filosófica: Mercurio en A9 sintetiza, busca el principio unificador, quiere ver el panorama completo.",
        10: "Mercurio en lo público: la comunicación profesional, la autoría, el pensamiento que deja huella institucional.",
        11: "La mente visionaria: Mercurio en A11 piensa en sistemas, en el futuro, en lo que aún no existe pero podría existir.",
        12: "La mente en disolución: Mercurio en A12 señala el pensamiento intuitivo, simbólico, la comprensión que viene del silencio.",
    },
    "venus": {
        1:  "El valor y el afecto en estado puro: lo que el alma ama, cómo atrae y qué considera bello. La firma estética y relacional fundamental.",
        2:  "Venus en polaridad: los valores se definen por contraste con el otro. El signo opuesto al natal revela lo que se busca en la relación para completarse.",
        3:  "Venus en A3: el amor que se comunica, que juega, que conecta con ligereza. La belleza de las palabras, la estética de la conversación.",
        4:  "Venus en A4: el amor arraigado en el origen, la belleza del hogar, los valores heredados. Lo que el corazón considera seguro.",
        5:  "Venus creativa: A5 es el armónico del romance y la expresión. Aquí Venus habla de la seducción, del arte, de la forma en que el amor se convierte en obra.",
        6:  "Venus en el servicio: los valores aplicados al trabajo cotidiano, la belleza de lo útil, el amor que se expresa en el cuidado.",
        7:  "Venus en el séptil: el amor que llega como destino, los encuentros que parecen escritos. La atracción que no se elige pero no puede evitarse.",
        8:  "Venus en transformación: el amor que muere y renace, la intimidad que exige vulnerabilidad total. La belleza que emerge del abismo.",
        9:  "Venus filosófica: los valores en búsqueda de sentido, el amor a la sabiduría, la estética del ideal.",
        10: "Venus en lo público: los valores proyectados en la carrera, la reputación ligada al gusto, el amor al reconocimiento.",
        11: "Venus colectiva: el amor a la humanidad, los valores del grupo, la belleza de lo que une.",
        12: "Venus en disolución: el amor incondicional, la compasión sin límites, la belleza de lo invisible.",
    },
    "marte": {
        1:  "La energía vital en su expresión directa: cómo actúa, lucha, desea y se afirma el alma. La firma del impulso primordial.",
        2:  "Marte en polaridad: la energía que necesita al otro para definirse. La tensión entre acción propia y reacción ante el opuesto.",
        3:  "Marte en A3: la energía que se expresa a través de la palabra, el debate, el movimiento mental. La acción rápida y adaptable.",
        4:  "Marte en A4: el esfuerzo que construye bases. La energía aplicada a fundar, proteger, perseverar. La fuerza que trabaja en silencio.",
        5:  "Marte creativo: A5 revela la energía que se convierte en estilo, en competencia brillante, en la voluntad de dejar marca.",
        6:  "Marte en el cuerpo: la energía que se disciplina, que se aplica al trabajo concreto. La fuerza que se vuelve rutina eficiente.",
        7:  "Marte séptil: la acción guiada por el destino, los impulsos que llevan a lugares inesperados pero necesarios.",
        8:  "Marte en transformación: la energía que enfrenta la crisis sin retroceder. El guerrero que emerge de la destrucción más fuerte.",
        9:  "Marte filosófico: la energía al servicio de la búsqueda, la acción inspirada por el ideal, el impulso hacia lo vasto.",
        10: "Marte en lo público: la ambición, la energía proyectada en la carrera y el logro social. El impulso de dejar una huella.",
        11: "Marte colectivo: la energía que activa grupos, que lidera causas, que impulsa el cambio sistémico.",
        12: "Marte en disolución: la energía que se entrega, que actúa desde la invisibilidad. La fuerza del sacrificio.",
    },
    "jupiter": {
        1:  "La expansión en estado puro: la fe, la generosidad, el sentido de abundancia. El modo en que el alma crece y bendice.",
        2:  "Júpiter en polaridad: el crecimiento que necesita al otro, la generosidad que se expande en la relación. La fe que se prueba en el contraste.",
        3:  "Júpiter en A3: la expansión a través del conocimiento, la palabra abundante, la mente que siempre quiere más.",
        4:  "Júpiter en A4: el crecimiento con raíces, la fe heredada, la abundancia que proviene del hogar y la memoria.",
        5:  "Júpiter creativo: A5 revela la generosidad que se expresa en la creación, el juego de alto vuelo, la grandiosidad con estilo.",
        6:  "Júpiter en el servicio: la expansión a través del trabajo útil, la fe que sana, la generosidad cotidiana.",
        7:  "Júpiter séptil: la buena fortuna inesperada, las oportunidades que llegan sin buscarlas. La gracia del destino.",
        8:  "Júpiter en transformación: el crecimiento que emerge de la crisis, la fe que se profundiza en el dolor.",
        9:  "Júpiter en su armónico propio: aquí la expansión es total. La sabiduría, el viaje, la búsqueda de sentido en toda su plenitud.",
        10: "Júpiter en lo público: el éxito social, la autoridad generosa, el crecimiento a través de la estructura institucional.",
        11: "Júpiter colectivo: la fe en la humanidad, la visión utópica, la expansión a través de redes y comunidades.",
        12: "Júpiter en disolución: la gracia invisible, la fe sin dogma, la expansión hacia lo trascendente.",
    },
    "saturno": {
        1:  "La estructura en estado puro: el principio de forma, límite y responsabilidad. El maestro interno que exige madurez.",
        2:  "Saturno en polaridad: la estructura que se define en la relación, el límite que necesita al otro para reconocerse. La responsabilidad compartida.",
        3:  "Saturno en A3: la mente que se disciplina, el pensamiento riguroso, la comunicación cuidadosa. El aprendizaje como obligación.",
        4:  "Saturno en A4: la estructura del origen, la herencia de responsabilidad, el peso del padre o la madre como ley interior.",
        5:  "Saturno creativo: A5 revela la disciplina al servicio del arte, la creatividad que requiere esfuerzo. El estilo que se construye con tiempo.",
        6:  "Saturno en el cuerpo: la disciplina aplicada a la salud y el trabajo. El cuerpo como campo de entrenamiento del alma.",
        7:  "Saturno séptil: los límites que llegan como destino, las restricciones que resultan necesarias. La estructura del karma.",
        8:  "Saturno en transformación: la crisis como maestra, el dolor que enseña. La muerte simbólica que produce madurez real.",
        9:  "Saturno filosófico: la estructura del pensamiento, la fe disciplinada, la búsqueda de sentido a través de la ley y el orden.",
        10: "Saturno en su armónico propio: la carrera, la autoridad, el legado. Aquí Saturno está en casa y su enseñanza es la más directa.",
        11: "Saturno colectivo: la responsabilidad hacia el grupo, la estructura que sostiene la comunidad, el compromiso con el futuro.",
        12: "Saturno en disolución: el límite que se disuelve, la estructura que aprende a rendirse. La lección final del maestro.",
    },
    "urano": {
        1:  "El impulso de ruptura en estado puro: la originalidad, la libertad, lo que no puede ser domesticado. La chispa de lo inesperado.",
        2:  "Urano en polaridad: la libertad que se define en contraste con el otro. La ruptura que necesita un polo opuesto para revelarse.",
        3:  "Urano en A3: la mente revolucionaria, las ideas disruptivas, la comunicación que despierta. El pensamiento que no puede seguir los carriles.",
        4:  "Urano en A4: la ruptura en los cimientos, la familia que libera o de la que se libera. El origen inusual como punto de partida.",
        5:  "Urano creativo: A5 revela la originalidad radical, el arte que rompe moldes, la voluntad de ser inconfundible.",
        6:  "Urano en el cuerpo: los hábitos que se interrumpen, la salud que requiere libertad. El sistema nervioso como antena.",
        7:  "Urano séptil: las rupturas que llegan como destino, los cambios que nadie planificó pero que resultaron necesarios.",
        8:  "Urano en transformación: la revolución interior, la crisis que libera. La muerte simbólica que produce el ser auténtico.",
        9:  "Urano filosófico: la búsqueda de verdad que rompe paradigmas, el conocimiento que no cabe en ningún sistema.",
        10: "Urano en lo público: la carrera disruptiva, la autoridad que reforma, el legado de cambio.",
        11: "Urano en su armónico propio: la visión colectiva en su máxima potencia. La revolución sistémica, la amistad que transforma.",
        12: "Urano en disolución: la liberación que viene del silencio, la ruptura invisible pero total.",
    },
    "neptuno": {
        1:  "La sensibilidad trascendente en estado puro: la porosidad, el sueño, la capacidad de fusión con lo que es más grande.",
        2:  "Neptuno en polaridad: la disolución que se define en la relación, la empatía proyectada en el otro. El amor sin límites que necesita contraste.",
        3:  "Neptuno en A3: la mente poética, la comunicación simbólica, el pensamiento que fluye entre lo real y lo imaginado.",
        4:  "Neptuno en A4: el hogar como misterio, los orígenes difusos o idealizados. La memoria del alma más antigua que el nacimiento.",
        5:  "Neptuno creativo: A5 revela la inspiración artística, la imaginación desbordante, la creación que viene del otro lado del velo.",
        6:  "Neptuno en el cuerpo: la sensibilidad somática, la salud que responde a lo sutil. La necesidad de límites claros en la vida cotidiana.",
        7:  "Neptuno séptil: los encuentros que disuelven, las relaciones que llegan como sueño. El destino en su forma más irreal.",
        8:  "Neptuno en transformación: la disolución total del ego, la mística del abismo. La crisis como puerta hacia lo inefable.",
        9:  "Neptuno filosófico: la búsqueda de Dios, el misticismo como camino, la fe que no necesita prueba.",
        10: "Neptuno en lo público: la carrera en el arte o la sanación, la vocación de servicio invisible. La imagen pública como proyección.",
        11: "Neptuno colectivo: el sueño compartido, la utopía, la empatía que abraza a toda la humanidad.",
        12: "Neptuno en su armónico propio: la disolución absoluta, el océano sin orillas. El retiro, la meditación, el contacto directo con lo sagrado.",
    },
    "pluton": {
        1:  "El poder transformador en estado puro: lo que no puede evitar transformarse, lo que regenera muriendo. La firma de la intensidad.",
        2:  "Plutón en polaridad: el poder que se define en relación al otro, las dinámicas de control y rendición. La transformación en el vínculo.",
        3:  "Plutón en A3: la mente que investiga lo oculto, la comunicación que transforma. Las palabras que no se pueden ignorar.",
        4:  "Plutón en A4: el poder en los cimientos, la familia como campo de transformación. Los secretos que vienen del linaje.",
        5:  "Plutón creativo: A5 revela la creación como acto de poder, el arte que provoca, la voluntad que deja marca imborrable.",
        6:  "Plutón en el cuerpo: la transformación que se manifiesta somáticamente. La salud como campo de regeneración.",
        7:  "Plutón séptil: las transformaciones que llegan como destino, los encuentros que cambian todo para siempre.",
        8:  "Plutón en su armónico propio: aquí la intensidad es máxima. La muerte y el renacimiento en estado puro. La alquimia.",
        9:  "Plutón filosófico: la búsqueda de verdad que no se detiene ante nada, la fe que ha atravesado el infierno.",
        10: "Plutón en lo público: el poder institucional, la carrera que transforma sistemas. El legado que no puede ignorarse.",
        11: "Plutón colectivo: la transformación sistémica, el poder al servicio del cambio social. La revolución como destino.",
        12: "Plutón en disolución: el poder que se entrega, la transformación invisible. La muerte que nadie ve pero todos sienten.",
    },
    # Alias sin tilde / abreviaciones frecuentes
    "mercurio": {
        1:  "La mente tal como fue configurada: el estilo nativo de pensar, percibir y comunicar. La firma intelectual básica del alma.",
        2:  "Mercurio en polaridad: la mente que aprende a través del diálogo y la contradicción. El signo opuesto al natal completa el modo de razonar.",
        3:  "Mercurio en su armónico propio: aquí la mente está en casa. A3 amplifica la curiosidad, la fluidez verbal, la capacidad de conectar.",
        4:  "La mente bajo esfuerzo: Mercurio en A4 habla del pensamiento que se construye con trabajo, de la concentración necesaria, del aprendizaje a través de la estructura.",
        5:  "La mente creativa: Mercurio en A5 revela el estilo de pensamiento original, el juego intelectual, la capacidad de generar ideas propias.",
        6:  "Mercurio en el ritmo cotidiano: cómo la mente organiza la vida práctica, el detalle, el análisis aplicado al trabajo y al cuerpo.",
        7:  "La mente en el séptil: ideas que llegan de modo inesperado, intuiciones, el pensamiento que trasciende la lógica ordinaria.",
        8:  "Mercurio en transformación: la mente que investiga lo oculto, que no teme el abismo. El signo de A8 señala en qué zona la inteligencia se profundiza por crisis.",
        9:  "La mente filosófica: Mercurio en A9 sintetiza, busca el principio unificador, quiere ver el panorama completo.",
        10: "Mercurio en lo público: la comunicación profesional, la autoría, el pensamiento que deja huella institucional.",
        11: "La mente visionaria: Mercurio en A11 piensa en sistemas, en el futuro, en lo que aún no existe pero podría existir.",
        12: "La mente en disolución: Mercurio en A12 señala el pensamiento intuitivo, simbólico, la comprensión que viene del silencio.",
    },
    "pluton": {
        1:  "El poder transformador en estado puro: lo que no puede evitar transformarse, lo que regenera muriendo. La firma de la intensidad.",
        2:  "Plutón en polaridad: el poder que se define en relación al otro, las dinámicas de control y rendición. La transformación en el vínculo.",
        3:  "Plutón en A3: la mente que investiga lo oculto, la comunicación que transforma. Las palabras que no se pueden ignorar.",
        4:  "Plutón en A4: el poder en los cimientos, la familia como campo de transformación. Los secretos que vienen del linaje.",
        5:  "Plutón creativo: A5 revela la creación como acto de poder, el arte que provoca, la voluntad que deja marca imborrable.",
        6:  "Plutón en el cuerpo: la transformación que se manifiesta somáticamente. La salud como campo de regeneración.",
        7:  "Plutón séptil: las transformaciones que llegan como destino, los encuentros que cambian todo para siempre.",
        8:  "Plutón en su armónico propio: aquí la intensidad es máxima. La muerte y el renacimiento en estado puro. La alquimia.",
        9:  "Plutón filosófico: la búsqueda de verdad que no se detiene ante nada, la fe que ha atravesado el infierno.",
        10: "Plutón en lo público: el poder institucional, la carrera que transforma sistemas. El legado que no puede ignorarse.",
        11: "Plutón colectivo: la transformación sistémica, el poder al servicio del cambio social. La revolución como destino.",
        12: "Plutón en disolución: el poder que se entrega, la transformación invisible. La muerte que nadie ve pero todos sienten.",
    },
    "jupiter": {
        1:  "La expansión en estado puro: la fe, la generosidad, el sentido de abundancia. El modo en que el alma crece y bendice.",
        2:  "Júpiter en polaridad: el crecimiento que necesita al otro, la generosidad que se expande en la relación. La fe que se prueba en el contraste.",
        3:  "Júpiter en A3: la expansión a través del conocimiento, la palabra abundante, la mente que siempre quiere más.",
        4:  "Júpiter en A4: el crecimiento con raíces, la fe heredada, la abundancia que proviene del hogar y la memoria.",
        5:  "Júpiter creativo: A5 revela la generosidad que se expresa en la creación, el juego de alto vuelo, la grandiosidad con estilo.",
        6:  "Júpiter en el servicio: la expansión a través del trabajo útil, la fe que sana, la generosidad cotidiana.",
        7:  "Júpiter séptil: la buena fortuna inesperada, las oportunidades que llegan sin buscarlas. La gracia del destino.",
        8:  "Júpiter en transformación: el crecimiento que emerge de la crisis, la fe que se profundiza en el dolor.",
        9:  "Júpiter en su armónico propio: aquí la expansión es total. La sabiduría, el viaje, la búsqueda de sentido en toda su plenitud.",
        10: "Júpiter en lo público: el éxito social, la autoridad generosa, el crecimiento a través de la estructura institucional.",
        11: "Júpiter colectivo: la fe en la humanidad, la visión utópica, la expansión a través de redes y comunidades.",
        12: "Júpiter en disolución: la gracia invisible, la fe sin dogma, la expansión hacia lo trascendente.",
    },
    "saturno": {
        1:  "La estructura en estado puro: el principio de forma, límite y responsabilidad. El maestro interno que exige madurez.",
        2:  "Saturno en polaridad: la estructura que se define en la relación, el límite que necesita al otro para reconocerse. La responsabilidad compartida.",
        3:  "Saturno en A3: la mente que se disciplina, el pensamiento riguroso, la comunicación cuidadosa. El aprendizaje como obligación.",
        4:  "Saturno en A4: la estructura del origen, la herencia de responsabilidad, el peso del padre o la madre como ley interior.",
        5:  "Saturno creativo: A5 revela la disciplina al servicio del arte, la creatividad que requiere esfuerzo. El estilo que se construye con tiempo.",
        6:  "Saturno en el cuerpo: la disciplina aplicada a la salud y el trabajo. El cuerpo como campo de entrenamiento del alma.",
        7:  "Saturno séptil: los límites que llegan como destino, las restricciones que resultan necesarias. La estructura del karma.",
        8:  "Saturno en transformación: la crisis como maestra, el dolor que enseña. La muerte simbólica que produce madurez real.",
        9:  "Saturno filosófico: la estructura del pensamiento, la fe disciplinada, la búsqueda de sentido a través de la ley y el orden.",
        10: "Saturno en su armónico propio: la carrera, la autoridad, el legado. Aquí Saturno está en casa y su enseñanza es la más directa.",
        11: "Saturno colectivo: la responsabilidad hacia el grupo, la estructura que sostiene la comunidad, el compromiso con el futuro.",
        12: "Saturno en disolución: el límite que se disuelve, la estructura que aprende a rendirse. La lección final del maestro.",
    },
}

# Genérico para planetas no mapeados aún
INTERP_GENERICA = {
    1:  "Posición natal: el modo primario de expresión de este planeta.",
    2:  "En A2 este planeta se define por la polaridad: el signo opuesto completa su significado.",
    3:  "En A3 la energía del planeta fluye con ligereza y creatividad espontánea.",
    4:  "En A4 la energía del planeta trabaja con esfuerzo para construir bases sólidas.",
    5:  "En A5 el planeta expresa su voluntad creativa con estilo propio.",
    6:  "En A6 la energía del planeta se disciplina al servicio del ritmo cotidiano.",
    7:  "En A7 el planeta opera en el territorio del destino: lo irracional y lo sincrónico.",
    8:  "En A8 el planeta enfrenta la transformación, la crisis y la regeneración.",
    9:  "En A9 el planeta busca integración filosófica y sentido amplio.",
    10: "En A10 el planeta se proyecta en la estructura social y la carrera.",
    11: "En A11 el planeta vibra en lo colectivo y la visión de futuro.",
    12: "En A12 el planeta se disuelve hacia la trascendencia y lo invisible.",
}

N_MAX = 12

# ─────────────────────────────────────────────
# FUNCIONES AUXILIARES
# ─────────────────────────────────────────────

def normalizar_nombre(nombre):
    """Normaliza el nombre del planeta para buscar en INTERP."""
    reemplazos = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "ü": "u", "ñ": "n",
    }
    n = nombre.lower()
    for orig, rep in reemplazos.items():
        n = n.replace(orig, rep)
    # Alias comunes
    alias = {
        "asc": "ascendente", "mc": "medioceilo", "nn": "nodo norte",
        "ns": "nodo sur",
    }
    return alias.get(n, n)


def obtener_interpretacion(nombre_normalizado, n):
    """Devuelve la interpretación para el planeta y armónico dado."""
    tabla = INTERP.get(nombre_normalizado, INTERP_GENERICA)
    if isinstance(tabla, dict):
        return tabla.get(n, INTERP_GENERICA.get(n, ""))
    return INTERP_GENERICA.get(n, "")


def grados_a_signo_str(theta, con_segundos=False):
    """Convierte grados absolutos a 'Signo GG°MM'' o 'Signo GG°MM'SS\"'"""
    theta = theta % 360
    for inicio, fin, nombre in GRADOS_A_SIGNO:
        if inicio <= theta < fin:
            en_signo = theta - inicio
            g = int(en_signo)
            resto_min = (en_signo - g) * 60
            m = int(resto_min)
            s = int((resto_min - m) * 60)
            if con_segundos:
                return f"{nombre} {g:02d}°{m:02d}'{s:02d}\""
            return f"{nombre} {g:02d}°{m:02d}'"
    return f"{theta:.3f}°"


def signo_de(theta):
    """Retorna solo el nombre del signo."""
    theta = theta % 360
    for inicio, fin, nombre in GRADOS_A_SIGNO:
        if inicio <= theta < fin:
            return nombre
    return "?"


def parsear_dms(texto):
    """Parsea '01°44'21"' o '01°44'' o '1.739'. Retorna grados decimales."""
    texto = texto.strip().replace("°", " ").replace("'", " ").replace('"', " ")
    partes = texto.split()
    try:
        g = float(partes[0]) if len(partes) > 0 else 0
        m = float(partes[1]) if len(partes) > 1 else 0
        s = float(partes[2]) if len(partes) > 2 else 0
        return g + m / 60 + s / 3600
    except Exception:
        raise ValueError(f"No pude parsear: '{texto}'")


def parsear_posicion(linea):
    """
    Parsea 'Planeta Signo GG°MM'SS"'
    Retorna (nombre, theta_absoluto)
    """
    partes = linea.strip().split()
    if len(partes) < 3:
        return None
    nombre = partes[0]
    signo  = partes[1].lower()
    # normalizar tildes en signo
    reemplazos = {"á":"a","é":"e","í":"i","ó":"o","ú":"u","ü":"u","ñ":"n"}
    for o, r in reemplazos.items():
        signo = signo.replace(o, r)
    if signo not in SIGNOS:
        raise ValueError(f"Signo no reconocido: '{partes[1]}'")
    base  = SIGNOS[signo]
    resto = " ".join(partes[2:])
    grados_en_signo = parsear_dms(resto)
    theta = base + grados_en_signo
    return nombre, theta


def calcular_oscilacion(theta, n_max=N_MAX):
    """
    Para cada armónico n, calcula la posición y el signo.
    Retorna lista de (n, theta_an, signo_an).
    """
    resultado = []
    for n in range(1, n_max + 1):
        theta_an = (theta * n) % 360
        resultado.append((n, theta_an, signo_de(theta_an)))
    return resultado


def detectar_eje(signos_visitados):
    """
    Dado un set de signos visitados, describe el patrón armónico:
    - 2 signos opuestos → eje binario
    - 4 signos de una cruz → cruz modal
    - 3 signos de un trígono → trígono elemental
    - múltiples cruces o trígonos → enumera los presentes
    - otro → lista de signos
    """
    OPUESTOS = {
        "Aries": "Libra", "Libra": "Aries",
        "Tauro": "Escorpio", "Escorpio": "Tauro",
        "Géminis": "Sagitario", "Sagitario": "Géminis",
        "Cáncer": "Capricornio", "Capricornio": "Cáncer",
        "Leo": "Acuario", "Acuario": "Leo",
        "Virgo": "Piscis", "Piscis": "Virgo",
    }
    CRUCES = {
        frozenset(["Aries","Libra","Cáncer","Capricornio"]): "Cruz Cardinal",
        frozenset(["Tauro","Escorpio","Leo","Acuario"]):     "Cruz Fija",
        frozenset(["Géminis","Sagitario","Virgo","Piscis"]): "Cruz Mutable",
    }
    TRIGONOS = {
        frozenset(["Aries","Leo","Sagitario"]):        "Trígono de Fuego",
        frozenset(["Tauro","Virgo","Capricornio"]):    "Trígono de Tierra",
        frozenset(["Géminis","Libra","Acuario"]):      "Trígono de Aire",
        frozenset(["Cáncer","Escorpio","Piscis"]):     "Trígono de Agua",
    }
    fs = frozenset(signos_visitados)

    # Caso 1: eje binario exacto
    if len(fs) == 2:
        s1, s2 = list(fs)
        if OPUESTOS.get(s1) == s2:
            return f"Eje binario {s1}–{s2} (polaridad pura)"
        return f"Eje {s1}–{s2}"

    # Caso 2: cruz exacta
    for clave, nombre in CRUCES.items():
        if clave == fs:
            return nombre + " completa"

    # Caso 3: trígono exacto
    for clave, nombre in TRIGONOS.items():
        if clave == fs:
            return nombre + " completo"

    # Caso 4: 3 de 4 de una cruz
    for clave, nombre in CRUCES.items():
        if clave.issuperset(fs) and len(fs) == 3:
            faltante = list(clave - fs)[0]
            return nombre + f" (3/4; falta {faltante})"

    # Caso 5: contiene una o más cruces completas + signos extra
    cruces_presentes = []
    signos_restantes = set(fs)
    for clave, nombre in CRUCES.items():
        if clave.issubset(fs):
            cruces_presentes.append(nombre)
            signos_restantes -= clave
    if cruces_presentes:
        desc = " + ".join(cruces_presentes)
        if signos_restantes:
            desc += " + " + ", ".join(sorted(signos_restantes))
        return desc

    # Caso 6: dos ejes opuestos (cuatro signos de dos cruces distintas)
    ejes = []
    visitados = set()
    for s in sorted(fs):
        if s not in visitados and OPUESTOS.get(s) in fs:
            opuesto = OPUESTOS[s]
            ejes.append(f"{s}–{opuesto}")
            visitados.add(s)
            visitados.add(opuesto)
    if ejes:
        resto = [s for s in sorted(fs) if s not in visitados]
        desc = "Ejes: " + ", ".join(ejes)
        if resto:
            desc += " + " + ", ".join(resto)
        return desc

    # Fallback
    return ", ".join(sorted(signos_visitados))


def barra(valor, maximo=1.0, ancho=28):
    lleno = int(valor / maximo * ancho)
    return "█" * lleno + "░" * (ancho - lleno)


# ─────────────────────────────────────────────
# ANÁLISIS PRINCIPAL
# ─────────────────────────────────────────────

def analizar_planeta(nombre, theta):
    """
    Imprime el análisis armónico completo para un único planeta.
    """
    nombre_norm = normalizar_nombre(nombre)
    oscilacion  = calcular_oscilacion(theta)
    signos_todos = set(s for _, _, s in oscilacion)

    # ── Encabezado ──────────────────────────────
    print("\n" + "═"*64)
    print(f"  ANÁLISIS ARMÓNICO · {nombre.upper()}")
    print("═"*64)
    print(f"  Posición natal : {grados_a_signo_str(theta, con_segundos=True)}")
    print(f"  θ absoluto     : {theta:.4f}°")
    print(f"  Signos visitados A1–A{N_MAX}: {detectar_eje(signos_todos)}")
    print("═"*64)

    # ── Tabla por armónico ───────────────────────
    print(f"\n  {'An':<5} {'Posición':<22} {'Signo':<14} Arquetipo")
    print("  " + "─"*60)
    for n, theta_an, signo_an in oscilacion:
        arq = ARQUETIPOS.get(n, "")
        print(f"  A{n:<4} {grados_a_signo_str(theta_an):<22} {signo_an:<14} {arq}")

    # ── Eje de oscilación detallado ──────────────
    print("\n" + "─"*64)
    print("  EJE DE OSCILACIÓN DETALLADO")
    print("─"*64)
    # Agrupar armónicos por signo
    por_signo: dict = {}
    for n, _, signo_an in oscilacion:
        por_signo.setdefault(signo_an, []).append(n)
    for signo, armonicos in sorted(por_signo.items(), key=lambda x: x[0]):
        nums = ", ".join([f"A{n}" for n in sorted(armonicos)])
        print(f"  {signo:<14} → {nums}")

    # ── Interpretaciones individuales ───────────
    print("\n" + "═"*64)
    print("  INTERPRETACIONES POR ARMÓNICO")
    print("═"*64)
    for n, theta_an, signo_an in oscilacion:
        arq  = ARQUETIPOS.get(n, "")
        asp  = NOMBRE_ASPECTOS.get(n, "")
        interp = obtener_interpretacion(nombre_norm, n)
        pos_str = grados_a_signo_str(theta_an, con_segundos=True)

        print(f"\n  ── A{n} · {arq}")
        print(f"     Posición  : {pos_str}  ({signo_an})")
        print(f"     Aspecto   : {asp}")
        # Wrapping manual para interpretar líneas largas
        palabras = interp.split()
        linea = "     "
        for palabra in palabras:
            if len(linea) + len(palabra) + 1 > 68:
                print(linea)
                linea = "     " + palabra + " "
            else:
                linea += palabra + " "
        if linea.strip():
            print(linea)

    # ── Resumen: top 3 armónicos más "tensos" ────
    # Usamos la distancia al límite de signo como proxy de tensión
    # (cuanto más cerca del límite, más se mueve hacia el siguiente con ±1°)
    print("\n" + "═"*64)
    print("  RESUMEN · LOS 3 ARMÓNICOS MÁS SIGNIFICATIVOS")
    print("═"*64)

    # Score simple: qué tan lejos está el planeta de los 0° del signo
    # (posición dentro del signo). Cerca de 0° o 30° = límite; mitad = centro.
    def score_significancia(theta_an):
        en_signo = theta_an % 30
        # cerca del centro (15°) es más estable; cerca de bordes es más tenso
        distancia_borde = min(en_signo, 30 - en_signo)
        return distancia_borde   # menor = más en el borde = más activo

    scores = [(n, theta_an, signo_an, score_significancia(theta_an))
              for n, theta_an, signo_an in oscilacion]
    # Ordenar por menor score (más en el límite = más activo armónicamente)
    top3 = sorted(scores, key=lambda x: x[3])[:3]

    for rango, (n, theta_an, signo_an, sc) in enumerate(top3, 1):
        arq    = ARQUETIPOS.get(n, "")
        interp = obtener_interpretacion(nombre_norm, n)
        # Primera oración del texto
        primera = interp.split(".")[0] + "."
        pos_str = grados_a_signo_str(theta_an, con_segundos=True)
        print(f"\n  {rango}. A{n} · {signo_an} · {arq}")
        print(f"     {pos_str}")
        # wrap
        palabras = primera.split()
        linea = "     "
        for p in palabras:
            if len(linea) + len(p) + 1 > 68:
                print(linea)
                linea = "     " + p + " "
            else:
                linea += p + " "
        if linea.strip():
            print(linea)

    print("\n" + "═"*64)
    print("  GEA · Grupo de Estudios Astrológicos")
    print("  Armónicos según John Addey / David Hamblin")
    print("═"*64 + "\n")


# ─────────────────────────────────────────────
# ENTRADA DE DATOS
# ─────────────────────────────────────────────

EJEMPLO_SOL  = "Sol Libra 01°43'56\""
EJEMPLO_LUNA = "Luna Sagitario 26°16'01\""

def pedir_datos():
    print("\n" + "─"*64)
    print("  ANÁLISIS ARMÓNICO DE UN ÚNICO PLANETA · GEA")
    print("─"*64)
    print()
    print("  Ingresá la posición de UN planeta en formato:")
    print("    Planeta Signo Grados°Minutos'Segundos\"")
    print()
    print("  Ejemplos:")
    print(f"    {EJEMPLO_SOL}")
    print(f"    {EJEMPLO_LUNA}")
    print()
    print("  Presioná Enter sin datos para analizar el Sol de Hernán.")
    print()

    while True:
        try:
            linea = input("  > ").strip()
        except EOFError:
            linea = ""

        if linea == "":
            print(f"\n  → Usando ejemplo: {EJEMPLO_SOL}\n")
            linea = EJEMPLO_SOL

        try:
            resultado = parsear_posicion(linea)
            if resultado:
                return resultado
            print("  ⚠ No pude leer la entrada. Verificá el formato e intentá de nuevo.")
        except ValueError as e:
            print(f"  ⚠ {e}")
            print("  Intentá de nuevo.")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    nombre, theta = pedir_datos()
    analizar_planeta(nombre, theta)


if __name__ == "__main__":
    main()
