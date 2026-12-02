# ============================================================
#   GLOSARIO DE IA + CLASIFICACIÓN + IA MÁS USADAS
#   + ¿QUÉ ES INTELIGENCIA? + LÍNEA DE TIEMPO + ÉTICA
#   + SISTEMA INTELIGENTE + ESQUEMA DE SISTEMA INTELIGENTE
#   + ESQUEMA GRÁFICO DENTRO DEL GLOSARIO
#   + RECONOCIMIENTO DE ROSTRO CON IA
#   + ALGORITMOS DE BÚSQUEDA + INFOGRAFÍA CON ENLACE PDF
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import random
import os
import json
import webbrowser

from PIL import Image, ImageTk, ImageDraw, ImageFont   # pip install pillow

ARCHIVO_DATOS = "datos_ia.json"
ENLACE_PDF_INFOGRAFIA = "file:///C:/Users/USER/Downloads/Algoritmos%20de%20b%C3%BAsqueda.html"

# ---------- 1. DATOS: GLOSARIO ----------
glosario = {
    "Procesamiento del Lenguaje Natural (PLN)":
        "Tecnología orientada a analizar, comprender, interpretar y generar el lenguaje de los seres humanos de forma autónoma.",
    "Máquinas Reactivas":
        "Categoría de IA que procesa la información del instante presente sin capacidad de almacenar memoria ni utilizar experiencias pasadas para tomar decisiones.",
    "Análisis Predictivo":
        "Metodología fundamentada en minería de datos, estadística y modelos de IA que analiza datos históricos para proyectar escenarios futuros, riesgos y oportunidades.",
    "Teoría de la Mente":
        "Modelo teórico de IA diseñado para comprender pensamientos, motivos y emociones humanas al interactuar con las personas.",
    "Autoconciencia":
        "El nivel más avanzado y teórico de IA, en el cual las máquinas no solo comprenderían emociones ajenas, sino que poseerían sentimientos y estados internos propios.",
    "Internet de las Cosas (IoT)":
        "Red de objetos y sensores conectados a Internet con capacidad para recolectar, intercambiar datos y realizar acciones automáticas sin intervención directa.",
    "Minería de Datos (Data Mining)":
        "Proceso soportado por IA para analizar grandes volúmenes de información no estructurada y extraer patrones o tendencias relevantes para la toma de decisiones.",
    "Análisis de Comportamiento de Usuarios (UEBA)":
        "Herramienta de ciberseguridad impulsada por IA que monitorea patrones de actividad e interacción para detectar anomalías o posibles ciberataques.",
    "Respuesta de Voz Interactiva (IVR)":
        "Sistemas automatizados de atención al cliente guiados por IA que procesan solicitudes de voz para optimizar la gestión de llamadas y recursos.",
    "Redes Neuronales Artificiales":
        "Estructuras computacionales inspiradas en los procesos cerebrales humanos para analizar volúmenes de datos y reconocer patrones complejos.",
    "Sistemas Expertos":
        "Soluciones de software que replican el razonamiento y juicio de un especialista humano con base en el conocimiento que este aplica.",
    "Agentes Inteligentes":
        "Artefactos o programas diseñados para percibir su entorno de forma continua y ejecutar acciones racionales para lograr metas fijadas.",
    "Sistema Inteligente":
        "Un Sistema Inteligente es una entidad (software, hardware o mixta) capaz de percibir su entorno, "
        "procesar la información recibida, razonar sobre ella, tomar decisiones y ejecutar acciones para "
        "alcanzar un objetivo, adaptándose a los cambios del ambiente.\n\n"
        "Componentes principales:\n"
        "• Sensores: capturan datos del entorno (cámaras, micrófonos, temperatura, etc.).\n"
        "• Percepción: interpreta y da significado a los datos crudos.\n"
        "• Representación del conocimiento: organiza la información.\n"
        "• Razonamiento / Motor de inferencia: deduce, aprende y decide.\n"
        "• Base de conocimiento y memoria: almacena hechos y experiencia.\n"
        "• Actuadores: ejecutan las acciones sobre el entorno.\n"
        "• Realimentación (feedback): el resultado vuelve como nueva entrada.\n\n"
        "Ejemplos: robots autónomos, asistentes virtuales, vehículos sin conductor, "
        "sistemas de recomendación, videojuegos con IA, drones, sistemas expertos.",
    "Esquema Gráfico de Sistema Inteligente":
        "Representación visual de los componentes de un Sistema Inteligente y del flujo "
        "de información entre ellos.\n\n"
        "El diagrama muestra cómo el sistema capta datos del entorno mediante sensores, "
        "los procesa y aplica técnicas de Inteligencia Artificial para tomar decisiones, "
        "las ejecuta a través de actuadores y recibe retroalimentación para aprender y adaptarse.\n\n"
        "🔽 Desplázate hacia abajo para ver el ESQUEMA GRÁFICO del sistema inteligente.",
    "Machine Learning (Aprendizaje Automático)":
        "Subcampo de la Inteligencia Artificial que usa modelos estadísticos y algoritmos para que la computadora aprenda de los datos sin ser programada explícitamente para cada tarea. Mejora su desempeño conforme recibe más experiencia.\n\n"
        "¿Para qué sirve?\n"
        "Permite predecir eventos, clasificar información, reconocer patrones y tomar decisiones automáticas a partir de ejemplos previos.\n\n"
        "Ejemplos cotidianos:\n"
        "• Filtros de spam en Gmail y Outlook.\n"
        "• Recomendaciones de Netflix, YouTube y Spotify.\n"
        "• Reconocimiento facial para desbloquear el celular.\n"
        "• Predicción del clima y de precios de vuelos.\n"
        "• Detección de fraudes bancarios en tiempo real.\n"
        "• Diagnóstico médico asistido por imágenes (radiografías, resonancias).\n"
        "• Traducción automática (Google Translate, DeepL).\n"
        "• Vehículos autónomos (Tesla, Waymo).\n\n"
        "Tipos principales:\n"
        "• Aprendizaje supervisado: entrena con datos etiquetados (ej. clasificar correos como spam / no spam).\n"
        "• Aprendizaje no supervisado: encuentra patrones sin etiquetas (ej. agrupar clientes por comportamiento).\n"
        "• Aprendizaje por refuerzo: aprende por prueba y error con recompensas (ej. AlphaGo, robots).",
    "Deep Learning (Aprendizaje Profundo)":
        "Subconjunto de las redes neuronales que entrena modelos con grandes cantidades de datos para abstraer y encontrar patrones en contextos complejos.",
    "Modelos de Lenguaje Grandes (LLM)":
        "Algoritmos de aprendizaje automático entrenados con volúmenes masivos de texto, capaces de reconocer, clasificar y generar redacciones de apariencia humana.",
    "Análisis Predictivo (enfoque combinado)":
        "Metodología que combina minería de datos, estadística y modelos de IA para analizar el pasado, proyectar escenarios e identificar riesgos u oportunidades.",
    "Sistemas de Recomendación":
        "Modelos predictivos orientados a pronosticar compras futuras e intereses de los usuarios evaluando su historial de navegación e interacciones previas.",
    "Optimización Logística y Diseño de Rutas":
        "Aplicación de algoritmos de IA orientada a planificar trayectos eficientes, monitorear flotillas de transporte y reducir el consumo de combustible.",
    "Modelos Semánticos":
        "Estructuras organizadas de datos generadas con asistencia de IA para acelerar la preparación de información y la creación de visualizaciones.",
    "Análisis Autoservicio":
        "Enfoque impulsado por IA que permite a los usuarios transformar solicitudes en lenguaje natural directamente en gráficos, cálculos y tablas sin requerir soporte técnico constante."
}

terminos = list(glosario.keys())


# ---------- 2. DATOS: CLASIFICACIÓN CLÁSICA ----------
clasificacion = {
    "IA Débil (Estrecha)":  {"imagen": "tesla.png",
                             "descripcion": "Sistemas especializados en una sola tarea. Ejemplo: asistentes de voz, recomendadores, autos autónomos."},
    "IA Fuerte o General":  {"imagen": "robot_humanoide.png",
                             "descripcion": "Sistemas con capacidad cognitiva equivalente a la humana, capaces de resolver cualquier tarea intelectual."},
    "IA Superinteligente":  {"imagen": "cortana.png",
                             "descripcion": "IA hipotética que superaría a la inteligencia humana en todos los aspectos (científico, social, creativo)."},
}


# ---------- 3. DATOS: IA MÁS UTILIZADAS ----------
ia_mas_usadas = [
    {"nombre": "ChatGPT",           "url": "https://chat.openai.com",              "desc": "Asistente conversacional de OpenAI. Líder mundial en visitas web."},
    {"nombre": "Gemini",            "url": "https://gemini.google.com",            "desc": "IA multimodal de Google, integrada en Workspace, Search y Android."},
    {"nombre": "Claude",            "url": "https://claude.ai",                    "desc": "Asistente de Anthropic, destacado en análisis de documentos largos."},
    {"nombre": "DeepSeek",          "url": "https://chat.deepseek.com",            "desc": "Modelo avanzado para razonamiento, programación y problemas académicos."},
    {"nombre": "Grok",              "url": "https://grok.com",                     "desc": "IA de xAI enfocada en búsqueda de la verdad y datos en tiempo real."},
    {"nombre": "Perplexity",        "url": "https://www.perplexity.ai",            "desc": "Motor de respuestas que combina búsqueda web con citas conversacionales."},
    {"nombre": "Microsoft Copilot", "url": "https://copilot.microsoft.com",        "desc": "Asistente de Microsoft integrado en Microsoft 365 y programación."},
    {"nombre": "Character.ai",      "url": "https://character.ai",                 "desc": "Plataforma de chat con personajes de IA personalizables."},
    {"nombre": "Canva",             "url": "https://www.canva.com",                "desc": "Herramienta de diseño gráfico con IA (Magic Suite)."},
    {"nombre": "Notion",            "url": "https://www.notion.so",                "desc": "Espacio de trabajo con IA para notas, bases de datos y productividad."},
    {"nombre": "Midjourney",        "url": "https://www.midjourney.com",           "desc": "Generador de imágenes artísticas de alta calidad a partir de texto."},
    {"nombre": "Suno",              "url": "https://suno.com",                     "desc": "Plataforma de generación de música con IA (voces, instrumentos y letras)."},
    {"nombre": "DALL-E",            "url": "https://openai.com/dall-e-3",          "desc": "Modelo de generación de imágenes de OpenAI integrado en ChatGPT."},
    {"nombre": "GitHub Copilot",    "url": "https://github.com/features/copilot",  "desc": "Asistente de programación con IA que autocompleta código en tu editor."},
]


# ---------- 4. DATOS: ¿QUÉ ES INTELIGENCIA? ----------
contenido_inteligencia = [
    ("intro", "", "La Inteligencia Artificial se construyó con base en conocimientos y teorías existentes en otras áreas del conocimiento."),
    ("h1",    "¿Qué es Inteligencia?", ""),
    ("sub",   "", "La inteligencia es la habilidad de:"),
    ("bul",   "", "Razonar"),
    ("bul",   "", "Resolver problemas"),
    ("bul",   "", "Comprender ideas"),
    ("bul",   "", "Aprender de la experiencia"),
    ("bul",   "", "Adquirir y aplicar conocimiento"),
    ("bul",   "", "Percibir y manipular objetos"),
    ("h1",    "Áreas del conocimiento que dieron origen a la IA", ""),
    ("area",  "Filosofía",
     "Aristóteles (300 AC) describe de forma estructurada la forma en que el ser humano produce conclusiones racionales a partir de un grupo de premisas (silogismos)."),
    ("area",  "Matemáticas",
     "Razonamiento con algoritmos. El cálculo brindó las herramientas que permiten la modelación de diferentes tipos de fenómenos."),
    ("area",  "Psicología",
     "Refuerza la idea de que los humanos y otros animales pueden ser considerados como máquinas para el procesamiento de información. Psicólogos como Piaget y Craik definieron teorías como el conductismo y la psicología cognitiva."),
    ("area",  "Computación",
     "Las teorías de la IA encuentran un medio para su implementación en artefactos y en el modelado cognitivo a través de las computadoras."),
    ("area",  "Lingüística",
     "Aporta un área híbrida conocida como lingüística computacional o procesamiento del lenguaje natural."),
    ("area",  "Economía",
     "Área experta en la toma de decisiones, ya que éstas implican la pérdida o ganancia del rendimiento. Incluye la teoría de la decisión (que combina probabilidad y utilidad), la teoría de juegos para pequeñas economías y los procesos de decisión de Markov para procesos secuenciales, entre otras."),
    ("area",  "Neurociencia",
     "Ha contribuido a la IA con los conocimientos recabados sobre la forma en que el cerebro procesa la información."),
    ("h1",    "Inteligencia Artificial", ""),
    ("def",   "", "La Inteligencia Artificial es un campo interdisciplinario dedicado al diseño de sistemas capaces de realizar tareas asociadas con la inteligencia humana, como aprender, razonar, reconocer patrones, comprender lenguaje, resolver problemas y tomar decisiones."),
]


# ---------- 4-B. DATOS: ENSAYO ÉTICA Y ASPECTOS SOCIALES ----------
contenido_etica = [
    ("intro", "", "La inteligencia artificial ha dejado de ser un tema exclusivo de laboratorios y películas de ciencia ficción para convertirse en una tecnología cotidiana que influye en cómo trabajamos, nos comunicamos, aprendemos y tomamos decisiones. Este crecimiento acelerado plantea preguntas urgentes sobre los valores que guían su desarrollo y las consecuencias sociales que genera en la vida de las personas."),
    ("h1", "1. ¿Qué es la ética en la Inteligencia Artificial?", ""),
    ("sub", "", "La ética de la IA es la rama del conocimiento que estudia los principios morales, los valores y las normas que deben regir el diseño, desarrollo, despliegue y uso de los sistemas inteligentes. No se limita a evitar daños: busca garantizar que la tecnología sirva al bien común y respete la dignidad humana."),
    ("area", "Principios rectores",
     "Beneficencia (buscar el bienestar humano), No maleficencia (evitar causar daño), Autonomía (respetar la libertad de decisión), Justicia (distribución equitativa de beneficios y cargas) y Explicabilidad (sistemas comprensibles para las personas afectadas)."),
    ("h1", "2. Privacidad y protección de datos", ""),
    ("sub", "", "Los sistemas de IA se alimentan de datos, y muchos de ellos son personales: rostros, voces, ubicaciones, hábitos de consumo, conversaciones. La recolección masiva ha creado una economía de la vigilancia en la que la información íntima se convierte en materia prima."),
    ("bul", "", "Riesgo: perfilado masivo sin consentimiento informado."),
    ("bul", "", "Riesgo: filtración de datos biométricos irreversibles."),
    ("bul", "", "Riesgo: vigilancia estatal y corporativa permanente."),
    ("bul", "", "Necesidad: marcos legales como el GDPR europeo o la LFPDPPP en México."),
    ("h1", "3. Sesgos algorítmicos y discriminación", ""),
    ("sub", "", "Un sistema de IA aprende de datos históricos. Si esos datos contienen prejuicios —de género, raza, clase social, religión—, el algoritmo los reproduce y los amplifica a gran escala."),
    ("area", "Casos reales",
     "Sistemas de contratación que descartan currículums de mujeres, algoritmos de justicia predictiva que asignan penas más severas a personas afrodescendientes, o modelos de reconocimiento facial con mayor tasa de error en pieles oscuras."),
    ("sub", "", "La solución no es solo técnica: requiere diversidad en los equipos de desarrollo, auditorías algorítmicas y participación de comunidades afectadas."),
    ("h1", "4. Impacto en el empleo y el trabajo", ""),
    ("sub", "", "La automatización ha transformado industrias enteras. Mientras algunos empleos desaparecen, surgen otros que requieren nuevas habilidades. El desafío ético es que la transición no deje a millones de personas atrás."),
    ("bul", "", "Automatización de tareas repetitivas (manufactura, atención al cliente, transporte)."),
    ("bul", "", "Auge de nuevos perfiles: científicos de datos, etiquetadores, auditores de IA."),
    ("bul", "", "Riesgo de precarización en la economía de plataformas, donde los algoritmos gestionan sin garantías laborales."),
    ("def", "", "La pregunta clave no es cuántos empleos se pierden, sino cómo se redistribuyen los beneficios de la productividad."),
    ("h1", "5. Decisiones autónomas y responsabilidad", ""),
    ("sub", "", "Cuando un vehículo autónomo atropella a un peatón, cuando un algoritmo médico yerra un diagnóstico o cuando un sistema judicial recomienda una condena injusta, surge la pregunta: ¿quién es responsable?"),
    ("bul", "", "El programador que diseñó el sistema."),
    ("bul", "", "La empresa que lo comercializó."),
    ("bul", "", "El usuario que lo operó."),
    ("bul", "", "El propio sistema, que carece de conciencia moral."),
    ("area", "Trampa de la responsabilidad",
     "La cadena de responsabilidad se diluye cuando intervienen muchas manos. Por eso se habla de 'responsabilidad distribuida' y de la necesidad de marcos legales que asignen deberes claros a cada actor."),
    ("h1", "6. Transparencia y explicabilidad", ""),
    ("sub", "", "Los modelos de Deep Learning son 'cajas negras': toman decisiones sin que podamos entender del todo cómo llegaron a ellas. Esto es problemático en ámbitos donde las decisiones afectan derechos fundamentales."),
    ("bul", "", "Un médico necesita saber por qué la IA sugiere un tratamiento."),
    ("bul", "", "Un juez necesita entender por qué el algoritmo recomienda cierta medida."),
    ("bul", "", "Un ciudadano necesita conocer por qué se le negó un crédito o un empleo."),
    ("def", "", "La explicabilidad no siempre es total, pero debe ser suficiente para permitir la rendición de cuentas y la impugnación de decisiones."),
    ("h1", "7. Desigualdad social y brecha digital", ""),
    ("sub", "", "La IA no se distribuye de manera uniforme. Los países y comunidades con mayor infraestructura tecnológica concentran los beneficios, mientras otros quedan rezagados."),
    ("bul", "", "Brecha de acceso: millones sin internet estable ni dispositivos."),
    ("bul", "", "Brecha de conocimiento: falta de formación en habilidades digitales."),
    ("bul", "", "Brecha de datos: los países del sur global están subrepresentados en los datasets que entrenan a los grandes modelos."),
    ("area", "Consecuencia",
     "Los sistemas de IA pueden reproducir y profundizar las desigualdades económicas, educativas y sanitarias ya existentes si no se diseñan con criterios de inclusión."),
    ("h1", "8. Regulación y gobernanza global", ""),
    ("sub", "", "Distintos actores han propuesto marcos para orientar el desarrollo ético de la IA. Sin coordinación internacional, el riesgo es una carrera sin reglas claras."),
    ("area", "Iniciativas destacadas",
     "Recomendaciones de la UNESCO sobre la ética de la IA (2021), Reglamento Europeo de IA (AI Act, 2024), principios de la OCDE, y propuestas de organismos como la IEEE con su estándar Ethically Aligned Design."),
    ("bul", "", "Desafío: regular sin frenar la innovación."),
    ("bul", "", "Desafío: evitar que las empresas trasladen sus operaciones a jurisdicciones laxas."),
    ("bul", "", "Desafío: garantizar la participación de la sociedad civil en las decisiones."),
    ("h1", "9. El futuro de la ética en la IA", ""),
    ("sub", "", "El debate ético no termina: se transforma al mismo ritmo que la tecnología. Los temas emergentes incluyen la IA generativa, los agentes autónomos, la manipulación de la opinión pública, los deepfakes, el uso militar y la posible conciencia artificial."),
    ("def", "", "La ética en la IA no es un obstáculo para el progreso: es su brújula. Sin ella, la innovación puede convertirse en una fuerza que amplifique las peores tendencias humanas."),
    ("h1", "Conclusión", ""),
    ("sub", "", "La Inteligencia Artificial es una de las tecnologías más transformadoras de nuestro tiempo. Su potencial para mejorar la medicina, la educación, la sostenibilidad y la calidad de vida es inmenso, pero también lo son los riesgos de exclusión, vigilancia, discriminación y pérdida de autonomía."),
    ("def", "", "El futuro de la IA no depende solo de sus capacidades técnicas, sino de las decisiones éticas y sociales que tomemos hoy. Construir una IA al servicio de la humanidad exige transparencia, responsabilidad, inclusión y, sobre todo, un compromiso colectivo con la dignidad de todas las personas."),
]


# ---------- 4-C. DATOS: ALGORITMOS DE BÚSQUEDA ----------
contenido_busqueda = [
    ("intro", "", "Un algoritmo de búsqueda es una técnica utilizada para localizar datos específicos dentro de un conjunto de datos, un concepto fundacional de la informática aplicable a campos como los motores de búsqueda, las bases de datos y la inteligencia artificial."),

    ("h1", "1. ¿Qué es un algoritmo de búsqueda?", ""),
    ("sub", "", "Definición formal: dado un conjunto de estados y un conjunto de operadores que transforman un estado en otro, un algoritmo de búsqueda explora el espacio de estados hasta encontrar un estado objetivo (meta) o determinar que no existe."),
    ("def", "", "Un algoritmo de búsqueda responde a la pregunta: ¿cómo paso de un estado inicial a un estado meta con el menor costo posible?"),
    ("bul", "", "Estado inicial: punto de partida de la búsqueda."),
    ("bul", "", "Estado meta: condición que se desea alcanzar."),
    ("bul", "", "Operadores: acciones válidas que transforman un estado en otro."),
    ("bul", "", "Espacio de estados: conjunto de todos los estados alcanzables."),
    ("bul", "", "Costo: valor asociado a cada acción (tiempo, distancia, energía, dinero)."),

    ("h1", "2. Elementos que intervienen en un algoritmo de búsqueda", ""),
    ("area", "Estado", "Configuración del mundo en un instante determinado. Ejemplo: posición de las piezas en un tablero de ajedrez."),
    ("area", "Estado inicial", "Estado desde el cual comienza la búsqueda. Ejemplo: posición inicial de un laberinto."),
    ("area", "Estado objetivo (meta)", "Estado que satisface la condición de éxito. Ejemplo: la salida del laberinto."),
    ("area", "Operadores / acciones", "Funciones que generan estados sucesores a partir de un estado dado. Ejemplo: mover arriba, abajo, izquierda, derecha."),
    ("area", "Espacio de estados", "Grafo implícito formado por todos los estados y transiciones posibles."),
    ("area", "Función de costo (g)", "Costo acumulado desde el estado inicial hasta un nodo. Ejemplo: kilómetros recorridos."),
    ("area", "Heurística (h)", "Estimación del costo restante hasta la meta. Ejemplo: distancia en línea recta al destino."),
    ("area", "Frontera (fringe)", "Conjunto de nodos generados pero aún no expandidos. Se gestiona con cola, pila o cola de prioridad."),
    ("area", "Nodo expandido", "Estado ya visitado y cuyos sucesores han sido generados."),
    ("area", "Camino / solución", "Secuencia de operadores que lleva del estado inicial al estado meta."),

    ("h1", "3. Ejemplo paso a paso: laberinto 5×5", ""),
    ("sub", "", "Considera un laberinto en el que un agente debe ir de la casilla (0,0) a la casilla (4,4)."),
    ("area", "Estado inicial", "Posición (0,0) del agente."),
    ("area", "Estado objetivo", "Posición (4,4) con la salida."),
    ("area", "Operadores", "Mover arriba (↑), abajo (↓), izquierda (←), derecha (→), siempre que la casilla no sea un muro."),
    ("area", "Espacio de estados", "Las 25 casillas del laberinto conectadas por las aristas de movimiento válidas."),
    ("area", "Función de costo", "Cada movimiento cuesta 1 (o el peso de la casilla si hay terreno difícil)."),
    ("area", "Heurística", "Distancia Manhattan: |x−4| + |y−4|. Sirve para A* y para BFS informada."),
    ("sub", "", "Traza de BFS (anchura): desde (0,0) se visitan primero (0,1) y (1,0), luego sus vecinos, etc., hasta alcanzar (4,4). Garantiza el camino más corto en número de pasos."),
    ("sub", "", "Traza de A*: en cada paso expande el nodo con menor f = g + h, por lo que llega a la meta visitando muchos menos nodos que BFS."),

    ("h1", "4. Clasificación de los algoritmos de búsqueda", ""),
    ("sub", "", "Los algoritmos se clasifican según la información que usan y la estrategia que siguen."),

    ("area", "4.1  Búsqueda no informada (a ciegas)",
     "No usan conocimiento adicional sobre el dominio. Solo distinguen meta de no-meta. Son sistemáticos y completos, pero pueden ser muy costosos en espacios grandes."),
    ("bul", "", "BFS (Búsqueda en Anchura): explora por niveles. Completo y óptimo si el costo es uniforme. Usa cola FIFO."),
    ("bul", "", "DFS (Búsqueda en Profundidad): explora una rama hasta el fondo. Usa pila LIFO. Puede no terminar en grafos con ciclos."),
    ("bul", "", "Búsqueda de costo uniforme (UCS): expande por menor g(n). Óptimo con costos positivos. Usa cola de prioridad."),
    ("bul", "", "Búsqueda en profundidad limitada (DLS): DFS con un límite de profundidad."),
    ("bul", "", "Búsqueda iterativa en profundidad (IDS): repite DLS con límites crecientes. Combina ventajas de BFS y DFS."),
    ("bul", "", "Búsqueda bidireccional: busca desde el inicio y desde la meta simultáneamente."),

    ("area", "4.2  Búsqueda informada (heurística)",
     "Utiliza una función heurística h(n) que estima el costo restante hasta la meta. Es más eficiente, pero su óptimo depende de que la heurística sea admisible."),
    ("bul", "", "Búsqueda voraz (Greedy Best-First): expande el nodo con menor h(n). Rápida, pero no garantiza óptimo."),
    ("bul", "", "A* (A-estrella): expande el nodo con menor f(n) = g(n) + h(n). Óptimo si h es admisible y consistente. Es el algoritmo más usado en videojuegos y GPS."),
    ("bul", "", "IDA* (A* iterativo): A* con profundidad iterativa; bajo consumo de memoria."),

    ("area", "4.3  Búsqueda local",
     "Trabaja sobre una solución completa y la modifica para mejorarla. No mantiene camino ni historial. Se usa para optimización."),
    ("bul", "", "Ascenso de colinas (Hill Climbing): mejora localmente; puede atascarse en óptimos locales."),
    ("bul", "", "Recocido simulado (Simulated Annealing): acepta movimientos 'malos' con probabilidad decreciente para escapar de óptimos locales."),
    ("bul", "", "Búsqueda tabú: prohíbe movimientos recientes para diversificar la exploración."),

    ("area", "4.4  Algoritmos Evolutivos",
     "Se inspiran en la evolución biológica. Evolucionan una población de soluciones mediante selección, cruce y mutación a lo largo de las generaciones."),
    ("bul", "", "Algoritmos Genéticos (GA): usan cromosomas, cruce y mutación. Muy usados para problemas de optimización complejos."),
    ("bul", "", "Estrategias de Evolución (ES): orientadas a la optimización de parámetros continuos."),
    ("bul", "", "Programación Genética (GP): evoluciona programas o expresiones matemáticas."),

    ("area", "4.5  Búsqueda en juegos (adversaria)",
     "Dos agentes con objetivos opuestos. Se explora el árbol de juego."),
    ("bul", "", "Minimax: maximiza y minimiza alternativamente hasta una profundidad dada."),
    ("bul", "", "Poda alfa-beta: reduce el árbol de búsqueda descartando ramas que no pueden influir en la decisión."),
    ("bul", "", "Monte Carlo Tree Search (MCTS): combina simulación aleatoria con selección informada. Usado en AlphaGo."),

    ("area", "4.6  Búsqueda en espacios continuos",
     "Cuando el estado es un vector real (coordenadas, velocidades, parámetros)."),
    ("bul", "", "RRT (Rapidly-exploring Random Tree) y RRT* para planificación de movimiento."),
    ("bul", "", "Gradiente descendente y métodos cuasi-Newton para optimización."),

    ("h1", "5. Comparativa rápida", ""),
    ("area", "BFS", "Completo: sí · Óptimo: sí (costo uniforme) · Memoria: alta · Estrategia: cola."),
    ("area", "DFS", "Completo: no (en grafos infinitos) · Óptimo: no · Memoria: baja · Estrategia: pila."),
    ("area", "UCS", "Completo: sí · Óptimo: sí (costos positivos) · Memoria: alta · Estrategia: cola de prioridad por g."),
    ("area", "A*", "Completo: sí · Óptimo: sí (h admisible) · Memoria: alta · Estrategia: cola de prioridad por f = g + h."),
    ("area", "Greedy", "Completo: no siempre · Óptimo: no · Memoria: baja · Estrategia: cola de prioridad por h."),
    ("area", "Minimax + α-β", "Ámbito: juegos · Óptimo: sí con profundidad suficiente · Uso: ajedrez, damas, Go."),

    ("h1", "6. Aplicaciones reales", ""),
    ("bul", "", "GPS y mapas: A* sobre el grafo de carreteras."),
    ("bul", "", "Videojuegos: A* y navmesh para el movimiento de NPCs."),
    ("bul", "", "Robótica: RRT* para planificación de trayectorias."),
    ("bul", "", "Logística: optimización de rutas de reparto."),
    ("bul", "", "IA generativa: búsqueda en árbol de pensamientos (Tree of Thoughts) y en anchura (BFS) para razonamiento de LLMs."),
    ("def", "", "Los algoritmos de búsqueda son el motor silencioso de la IA: todo sistema que planifica, juega, navega o resuelve problemas los utiliza en algún nivel de su arquitectura."),
]


# ---------- 5. DATOS: LÍNEA DE TIEMPO ----------
ENLACE_PREZI = "https://prezi.com/craft/room/5bf38df1-7223-401e-9012-95e664248e90?referral_token=yqkG8OlnB3FN"

linea_tiempo = [
    ("380 a.C.", "Aristóteles y los silogismos",
     "El filósofo griego describe de forma estructurada cómo el ser humano produce conclusiones racionales a partir de premisas. Primer antecedente del razonamiento lógico."),
    ("1842", "Ada Lovelace y la máquina analítica",
     "Ada Lovelace escribe el primer algoritmo destinado a ser procesado por una máquina. Es considerada la primera programadora de la historia."),
    ("1943", "El primer modelo de neurona artificial",
     "Warren McCulloch y Walter Pitts publican el primer modelo matemático de una neurona artificial."),
    ("1946", "ENIAC, la primera computadora electrónica",
     "Se construye el ENIAC en la Universidad de Pensilvania. Marcó el inicio de la era computacional moderna."),
    ("1950", "Alan Turing y el Test de Turing",
     "Alan Turing publica 'Computing Machinery and Intelligence' y plantea: '¿Pueden pensar las máquinas?'."),
    ("1951", "Primera red neuronal computarizada",
     "Marvin Minsky y Dean Edmonds construyen SNARC, la primera red neuronal implementada en hardware."),
    ("1956", "Nace el término 'Inteligencia Artificial'",
     "John McCarthy acuña el término durante la Conferencia de Dartmouth."),
    ("1957", "Frank Rosenblatt inventa el Perceptrón",
     "Rosenblatt desarrolla el Perceptrón, una red neuronal de una sola capa capaz de aprender."),
    ("1958", "LISP, el lenguaje de la IA",
     "John McCarthy crea LISP, el lenguaje de programación que se convertiría en el estándar para la investigación en IA."),
    ("1959", "Arthur Samuel acuña 'Machine Learning'",
     "Samuel introduce el término 'machine learning' con su programa de damas que aprendía de la experiencia."),
    ("1965", "DENDRAL, primer sistema experto",
     "Feigenbaum, Buchanan y Lederberg desarrollan DENDRAL, el primer sistema experto para análisis químico."),
    ("1966", "ELIZA, el primer chatbot",
     "Joseph Weizenbaum crea ELIZA, el primer bot de chat diseñado para simular una conversación humana."),
    ("1968", "GMDH, precursor del Deep Learning",
     "Alexey Ivakhnenko introduce el GMDH, considerado el precursor del aprendizaje profundo moderno."),
    ("1969", "El libro 'Perceptrons' y la primera crisis",
     "Minsky y Papert publican 'Perceptrons', demostrando las limitaciones de las redes de una sola capa."),
    ("1973", "Primer Invierno de la IA (1974-1980)",
     "El informe Lighthill en Reino Unido critica duramente la investigación en IA y provoca recortes masivos de financiamiento."),
    ("1979", "Neocognitron, precursor de las CNN",
     "Kunihiko Fukushima desarrolla el Neocognitron, una arquitectura precursora de las redes convolucionales modernas."),
    ("1980", "Primer sistema experto comercial: XCON",
     "DEC implementa XCON (R1), el primer sistema experto comercial exitoso."),
    ("1982", "Redes de Hopfield y máquinas de Boltzmann",
     "John Hopfield introduce las redes de Hopfield. Se popularizan las máquinas de Boltzmann para el aprendizaje."),
    ("1986", "Redescubrimiento del algoritmo de retropropagación",
     "Geoffrey Hinton, David Rumelhart y Ronald Williams popularizan el algoritmo de backpropagation."),
    ("1987", "Segundo Invierno de la IA (1987-1993)",
     "El colapso del mercado de máquinas LISP y el fracaso comercial de los sistemas expertos provocan el segundo invierno de la IA."),
    ("1990", "La IA se integra en la industria",
     "La IA se aplica en logística, diagnóstico médico y finanzas."),
    ("1992", "TD-Gammon, aprendizaje por refuerzo",
     "Gerald Tesauro crea TD-Gammon, un programa de backgammon basado en redes neuronales."),
    ("1997", "Deep Blue vence a Kasparov",
     "La supercomputadora de IBM derrota al campeón mundial de ajedrez Garry Kasparov."),
    ("1997", "Nacen las redes LSTM",
     "Sepp Hochreiter y Jürgen Schmidhuber publican las redes LSTM (Long Short-Term Memory)."),
    ("1998", "MNIST y el reconocimiento de dígitos",
     "Yann LeCun y su equipo publican el dataset MNIST y la arquitectura LeNet-5."),
    ("2002", "Torch, primera librería open source de ML",
     "Se lanza Torch, la primera librería de aprendizaje automático de código abierto."),
    ("2006", "Nace el término 'Deep Learning'",
     "Geoffrey Hinton publica su trabajo sobre redes de creencia profundas y acuña el término 'deep learning'."),
    ("2009", "ImageNet, el gran dataset visual",
     "Fei-Fei Li y su equipo lanzan ImageNet, un dataset con millones de imágenes etiquetadas."),
    ("2010", "Kinect y Kaggle",
     "Microsoft lanza Kinect para Xbox 360. Se funda Kaggle, plataforma de competencias de ML."),
    ("2011", "IBM Watson vence en Jeopardy!",
     "IBM Watson derrota a los campeones humanos del programa Jeopardy!."),
    ("2011", "Nace Siri",
     "Apple integra Siri en el iPhone 4S, el primer asistente virtual masivo basado en IA."),
    ("2012", "AlexNet y la revolución del Deep Learning",
     "AlexNet gana la competencia ImageNet con un error del 15.3%."),
    ("2013", "Word2Vec y los embeddings de palabras",
     "Tomas Mikolov y su equipo de Google introducen word2vec."),
    ("2014", "GANs: redes generativas antagónicas",
     "Ian Goodfellow inventa las GANs (Generative Adversarial Networks)."),
    ("2015", "TensorFlow y el auge del open source",
     "Google lanza TensorFlow, su librería de código abierto para machine learning."),
    ("2016", "AlphaGo vence a Lee Sedol",
     "AlphaGo de DeepMind derrota 4-1 al campeón mundial de Go Lee Sedol."),
    ("2017", "Transformer: la arquitectura clave",
     "Investigadores de Google publican 'Attention Is All You Need'."),
    ("2018", "BERT y GPT-1: la era de los transformers",
     "Google lanza BERT y OpenAI presenta GPT-1."),
    ("2019", "GPT-2 y el debate sobre la ética",
     "OpenAI lanza GPT-2 con 1.500 millones de parámetros."),
    ("2020", "GPT-3: 175.000 millones de parámetros",
     "OpenAI presenta GPT-3, un modelo capaz de generar texto de apariencia humana."),
    ("2020", "AlphaFold resuelve el plegamiento de proteínas",
     "DeepMind presenta AlphaFold, que resuelve un desafío científico de 50 años."),
    ("2021", "DALL-E y la IA generativa visual",
     "OpenAI presenta DALL-E, un modelo que genera imágenes a partir de descripciones textuales."),
    ("2022", "ChatGPT y la IA generativa masiva",
     "OpenAI lanza ChatGPT el 30 de noviembre. Alcanza 100 millones de usuarios en 2 meses."),
    ("2022", "Imagen y la IA generativa de texto a imagen",
     "Google presenta Imagen, un modelo de difusión para generación de imágenes fotorrealistas."),
    ("2023", "GPT-4 y la multimodalidad",
     "OpenAI lanza GPT-4, con capacidad para procesar texto e imágenes."),
    ("2023", "Llama 2 y el auge de los modelos abiertos",
     "Meta lanza Llama 2, abriendo el camino para modelos de lenguaje de código abierto."),
    ("2024", "GPT-4o y la IA en tiempo real",
     "OpenAI presenta GPT-4o (omni), con capacidades de voz, visión y texto en tiempo real."),
    ("2024", "Sora y la generación de video",
     "OpenAI presenta Sora, un modelo de texto a video capaz de generar escenas realistas."),
    ("2024", "DeepSeek V3: IA abierta de alto rendimiento",
     "DeepSeek lanza V3, un modelo de lenguaje abierto de alto rendimiento."),
    ("2025", "DeepSeek R1 y el razonamiento abierto",
     "DeepSeek presenta R1, un modelo de razonamiento de código abierto."),
    ("2025", "IA multimodal y agentes autónomos",
     "Modelos como GPT-5, Gemini 2.0, Claude Opus 4 y Grok 3 integran texto, voz, imagen y video."),
    ("2025", "La IA en todas partes",
     "La inteligencia artificial se integra en todos los aspectos de la vida cotidiana."),
]


# ============================================================
#   6. PERSISTENCIA (guardar / cargar)
# ============================================================
def _ruta_datos():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, ARCHIVO_DATOS)


def cargar_datos_guardados():
    global glosario, terminos, clasificacion, ia_mas_usadas
    global contenido_inteligencia, linea_tiempo, contenido_etica
    global contenido_busqueda
    ruta = _ruta_datos()
    if not os.path.isfile(ruta):
        return False
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            d = json.load(f)
        if "glosario" in d:               glosario = d["glosario"]
        if "terminos" in d:               terminos = d["terminos"]
        if "clasificacion" in d:          clasificacion = d["clasificacion"]
        if "ia_mas_usadas" in d:          ia_mas_usadas = d["ia_mas_usadas"]
        if "contenido_inteligencia" in d: contenido_inteligencia = [tuple(x) for x in d["contenido_inteligencia"]]
        if "linea_tiempo" in d:           linea_tiempo = [tuple(x) for x in d["linea_tiempo"]]
        if "contenido_etica" in d:        contenido_etica = [tuple(x) for x in d["contenido_etica"]]
        if "contenido_busqueda" in d:     contenido_busqueda = [tuple(x) for x in d["contenido_busqueda"]]
        print(f"OK Datos cargados desde {ruta}")
        return True
    except Exception as e:
        print(f"Error cargando datos: {e}")
        return False


def guardar_datos_actuales():
    datos = {
        "glosario": glosario,
        "terminos": terminos,
        "clasificacion": clasificacion,
        "ia_mas_usadas": ia_mas_usadas,
        "contenido_inteligencia": [list(x) for x in contenido_inteligencia],
        "linea_tiempo": [list(x) for x in linea_tiempo],
        "contenido_etica": [list(x) for x in contenido_etica],
        "contenido_busqueda": [list(x) for x in contenido_busqueda],
    }
    try:
        with open(_ruta_datos(), "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        print(f"OK Guardado en {_ruta_datos()}")
        return True
    except Exception as e:
        print(f"Error guardando: {e}")
        return False


# ============================================================
#   7. APLICACIÓN
# ============================================================
class GlosarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Glosario de IA + Clasificación + IA más usadas + Línea de Tiempo + Ética + Esquemas + Búsqueda + Infografía")
        self.root.geometry("1400x900")
        self.root.minsize(1100, 750)
        self.root.configure(bg="#1e1e2e")

        try:
            self.root.state('zoomed')
        except Exception:
            pass

        cargar_datos_guardados()

        self.vista_actual = "inteligencia"
        self._imagen_actual = None
        self.imagenes_originales = {}
        self.imagenes = {}

        self.zoom = 1.0
        self.zoom_min = 0.1
        self.zoom_max = 8.0
        self.zoom_paso = 0.15
        self._arrastrando = False
        self._drag_x = 0
        self._drag_y = 0

        # Esquema de sistema inteligente (menú)
        self.zoom_esq = 1.0
        self.imagen_esquema = None
        self._foto_esquema = None

        # Esquema gráfico dentro del glosario
        self._img_esquema_grafico = None
        self._fotos_esquema_glosario = []

        # --- Reconocimiento de Rostro ---
        self.zoom_rostro = 1.0
        self.imagen_rostro = None
        self._foto_rostro = None

        # --- Infografía de Búsqueda ---
        self.zoom_infografia = 1.0
        self.imagen_infografia = None
        self._foto_infografia = None

        self._cargar_imagenes()
        self._configurar_estilos()
        self._construir_ui()
        self._cargar_lista(terminos)

    # ---------- PERSISTENCIA (métodos) ----------
    def _guardar(self):
        if guardar_datos_actuales():
            try:
                self.lbl_estado.config(text="✔ Cambios guardados")
                self.root.after(2000, self._restaurar_estado)
            except Exception:
                pass

    def _restaurar_estado(self):
        try:
            self.lbl_estado.config(text="")
        except Exception:
            pass

    # ---------- IMÁGENES DE CLASIFICACIÓN ----------
    def _generar_imagen_simple(self, ruta, titulo, subtitulo, color_fondo, color_acento):
        ancho, alto = 1200, 800
        img = Image.new("RGB", (ancho, alto), color_fondo)
        draw = ImageDraw.Draw(img)
        try:
            fuente_titulo = ImageFont.truetype("arialbd.ttf", 90)
            fuente_sub    = ImageFont.truetype("arial.ttf", 42)
            fuente_pie    = ImageFont.truetype("arial.ttf", 28)
        except Exception:
            fuente_titulo = ImageFont.load_default()
            fuente_sub    = ImageFont.load_default()
            fuente_pie    = ImageFont.load_default()
        draw.rectangle([20, 20, ancho - 20, alto - 20], outline=color_acento, width=8)
        draw.rectangle([20, 20, ancho - 20, 140], fill=color_acento)
        draw.text((60, 45), "INTELIGENCIA ARTIFICIAL", fill=color_fondo, font=fuente_sub)
        bbox = draw.textbbox((0, 0), titulo, font=fuente_titulo)
        w_t = bbox[2] - bbox[0]
        draw.text(((ancho - w_t) / 2, 320), titulo, fill=color_acento, font=fuente_titulo)
        bbox = draw.textbbox((0, 0), subtitulo, font=fuente_sub)
        w_s = bbox[2] - bbox[0]
        draw.text(((ancho - w_s) / 2, 470), subtitulo, fill="#ffffff", font=fuente_sub)
        pie = "Generada automaticamente por el programa"
        bbox = draw.textbbox((0, 0), pie, font=fuente_pie)
        w_p = bbox[2] - bbox[0]
        draw.text(((ancho - w_p) / 2, alto - 100), pie, fill="#888888", font=fuente_pie)
        img.save(ruta, "PNG")

    def _cargar_imagenes(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        carpeta = os.path.join(base_dir, "imagenes")
        if not os.path.isdir(carpeta):
            os.makedirs(carpeta, exist_ok=True)
        generadores = {
            "tesla.png": ("IA DEBIL", "IA Estrecha - Tareas especificas", "#1e1e2e", "#f9e2af"),
            "robot_humanoide.png": ("IA FUERTE", "IA General - Como un humano", "#1e1e2e", "#89b4fa"),
            "cortana.png": ("IA SUPERINTELIGENTE", "Supera la inteligencia humana", "#1e1e2e", "#a6e3a1"),
        }
        for nombre, (titulo, sub, fondo, acento) in generadores.items():
            ruta = os.path.join(carpeta, nombre)
            if not os.path.isfile(ruta):
                try:
                    self._generar_imagen_simple(ruta, titulo, sub, fondo, acento)
                except Exception as e:
                    print(f"Error generando {ruta}: {e}")
            try:
                img = Image.open(ruta).convert("RGBA")
                self.imagenes_originales[nombre] = img
            except Exception as e:
                print(f"Aviso: no se pudo cargar {ruta}: {e}")
                self.imagenes_originales[nombre] = None

    # ---------- ESQUEMA DE SISTEMA INTELIGENTE (menú) ----------
    def _generar_esquema_sistema(self):
        import math
        ancho, alto = 1600, 1000
        fondo = "#1e1e2e"
        img = Image.new("RGB", (ancho, alto), fondo)
        draw = ImageDraw.Draw(img)
        try:
            f_titulo   = ImageFont.truetype("arialbd.ttf", 40)
            f_sub      = ImageFont.truetype("arial.ttf",   22)
            f_caja     = ImageFont.truetype("arialbd.ttf", 20)
            f_sub_caja = ImageFont.truetype("arial.ttf",   14)
            f_flecha   = ImageFont.truetype("ariali.ttf",  15)
        except Exception:
            f_titulo = f_sub = f_caja = f_sub_caja = f_flecha = ImageFont.load_default()
        azul    = "#89b4fa"; amarillo= "#f9e2af"; verde   = "#a6e3a1"
        rosa    = "#f38ba8"; morado  = "#cba6f7"; gris    = "#6c7086"; blanco  = "#e0e0e0"
        def caja(x1, y1, x2, y2, titulo, sub, color, relleno="#313244"):
            draw.rectangle([x1, y1, x2, y2], fill=relleno, outline=color, width=3)
            cx = (x1 + x2) // 2
            bbox = draw.textbbox((0, 0), titulo, font=f_caja)
            wt = bbox[2] - bbox[0]
            draw.text((cx - wt // 2, y1 + 12), titulo, fill=color, font=f_caja)
            if sub:
                bbox = draw.textbbox((0, 0), sub, font=f_sub_caja)
                ws = bbox[2] - bbox[0]
                draw.text((cx - ws // 2, y1 + 44), sub, fill=blanco, font=f_sub_caja)
        def flecha(x1, y1, x2, y2, color=azul, grosor=3, etiqueta=""):
            draw.line([(x1, y1), (x2, y2)], fill=color, width=grosor)
            ang = math.atan2(y2 - y1, x2 - x1)
            largo = 14
            for off in (0.45, -0.45):
                ax = x2 - largo * math.cos(ang + off)
                ay = y2 - largo * math.sin(ang + off)
                draw.line([(x2, y2), (ax, ay)], fill=color, width=grosor)
            if etiqueta:
                mx, my = (x1 + x2) // 2, (y1 + y2) // 2
                bbox = draw.textbbox((0, 0), etiqueta, font=f_flecha)
                wt = bbox[2] - bbox[0]
                draw.rectangle([mx - wt // 2 - 4, my - 10, mx + wt // 2 + 4, my + 12], fill=fondo)
                draw.text((mx - wt // 2, my - 8), etiqueta, fill=color, font=f_flecha)
        bbox = draw.textbbox((0, 0), "ESQUEMA DE UN SISTEMA INTELIGENTE", font=f_titulo)
        wt = bbox[2] - bbox[0]
        draw.text(((ancho - wt) // 2, 25), "ESQUEMA DE UN SISTEMA INTELIGENTE", fill=amarillo, font=f_titulo)
        sub = "Componentes, flujo de información y ciclo de realimentación"
        bbox = draw.textbbox((0, 0), sub, font=f_sub)
        ws = bbox[2] - bbox[0]
        draw.text(((ancho - ws) // 2, 78), sub, fill=blanco, font=f_sub)
        draw.rectangle([80, 130, ancho - 80, 960], outline=gris, width=2)
        draw.text((100, 140), "ENTORNO", fill=gris, font=f_caja)
        caja(600, 170, 1000, 240, "ENTORNO", "(Ambiente donde actúa el sistema)", morado)
        y_top, y_bot = 300, 420
        cajas = [
            ("SENSORES",      "Captan datos",       azul,    120),
            ("PERCEPCIÓN",    "Interpretan datos",  azul,    350),
            ("PROCESAMIENTO", "Razonamiento / IA",  amarillo, 580),
            ("DECISIÓN",      "Selecciona acción",  amarillo, 810),
            ("ACTUADORES",    "Ejecutan acciones",  verde,   1040),
        ]
        ancho_caja = 200
        for titulo, sub2, color, x in cajas:
            caja(x, y_top, x + ancho_caja, y_bot, titulo, sub2, color)
        for i in range(len(cajas) - 1):
            x1 = cajas[i][3] + ancho_caja
            x2 = cajas[i+1][3]
            flecha(x1, (y_top + y_bot) // 2, x2, (y_top + y_bot) // 2, color=blanco)
        caja(580, 510, 880, 590, "BASE DE CONOCIMIENTO", "Hechos, reglas, ontologías", morado)
        caja(920, 510, 1220, 590, "MEMORIA / APRENDIZAJE", "Experiencia acumulada", morado)
        flecha(730, 510, 690, 420, color=morado, grosor=2, etiqueta="consulta")
        flecha(1070, 510, 1010, 420, color=morado, grosor=2, etiqueta="aprende")
        flecha(1140, y_bot, 1140, 240, color=verde, grosor=3, etiqueta="acción")
        draw.line([(1140, 240), (1000, 240)], fill=verde, width=3)
        flecha(600, 205, 220, 205, color=rosa, grosor=3, etiqueta="resultado")
        draw.line([(220, 205), (220, y_top)], fill=rosa, width=3)
        flecha(220, 240, 220, y_top, color=rosa, grosor=3)
        leyenda_y = 660
        draw.rectangle([120, leyenda_y, ancho - 120, leyenda_y + 130], outline=gris, width=2)
        draw.text((140, leyenda_y + 8), "LEYENDA", fill=amarillo, font=f_caja)
        items = [
            (azul,    "Entrada / Percepción del entorno"),
            (amarillo,"Procesamiento y toma de decisiones"),
            (verde,   "Salida / Acción sobre el entorno"),
            (morado,  "Conocimiento y aprendizaje"),
            (rosa,    "Realimentación (feedback)"),
        ]
        for i, (color, texto) in enumerate(items):
            col = i % 2; fila = i // 2; x = 170 + col * 700
            y = leyenda_y + 48 + fila * 30
            draw.rectangle([x, y, x + 22, y + 22], fill=color)
            draw.text((x + 32, y + 2), texto, fill=blanco, font=f_sub_caja)
        draw.text((180, 830), "CICLO: Entorno → Sensores → Percepción → Procesamiento → Decisión → Actuadores → Entorno", fill=verde, font=f_sub)
        draw.text((180, 870), "El sistema aprende y se adapta gracias a la realimentación y la memoria.", fill=blanco, font=f_sub_caja)
        return img

    # ---------- ESQUEMA GRÁFICO (fondo blanco, dentro del glosario) ----------
    def _generar_esquema_grafico(self):
        import math
        ancho, alto = 1400, 1300
        img = Image.new("RGB", (ancho, alto), "#ffffff")
        draw = ImageDraw.Draw(img)
        try:
            f_titulo  = ImageFont.truetype("arialbd.ttf", 52)
            f_sub     = ImageFont.truetype("arial.ttf",   22)
            f_box_tit = ImageFont.truetype("arialbd.ttf", 24)
            f_box_txt = ImageFont.truetype("arial.ttf",   17)
            f_arrow   = ImageFont.truetype("arialbd.ttf", 15)
        except Exception:
            f_titulo = f_sub = f_box_tit = f_box_txt = f_arrow = ImageFont.load_default()
        draw.rounded_rectangle([300, 20, 1100, 105], radius=18, fill="#1e5799")
        txt = "Sistema Inteligente"
        bbox = draw.textbbox((0, 0), txt, font=f_titulo)
        w = bbox[2] - bbox[0]
        draw.text(((ancho - w) // 2, 35), txt, fill="#ffffff", font=f_titulo)
        sub1 = "Capta información del entorno, la procesa con técnicas de inteligencia artificial,"
        sub2 = "toma decisiones y actúa para lograr un objetivo."
        bbox = draw.textbbox((0, 0), sub1, font=f_sub); w = bbox[2] - bbox[0]
        draw.text(((ancho - w) // 2, 120), sub1, fill="#000000", font=f_sub)
        bbox = draw.textbbox((0, 0), sub2, font=f_sub); w = bbox[2] - bbox[0]
        draw.text(((ancho - w) // 2, 150), sub2, fill="#000000", font=f_sub)
        def caja(x1, y1, x2, y2, titulo, items, color_bg, color_border):
            draw.rounded_rectangle([x1, y1, x2, y2], radius=18, fill=color_bg, outline=color_border, width=3)
            bbox = draw.textbbox((0, 0), titulo, font=f_box_tit); w = bbox[2] - bbox[0]
            draw.text(((x1 + x2 - w) // 2, y1 + 15), titulo, fill="#000000", font=f_box_tit)
            y = y1 + 80
            for it in items:
                draw.text((x1 + 20, y), "•", fill="#000000", font=f_box_txt)
                draw.text((x1 + 40, y), it, fill="#000000", font=f_box_txt)
                y += 30
        def flecha(x1, y1, x2, y2, etiqueta="", color="#000000", grosor=3):
            draw.line([(x1, y1), (x2, y2)], fill=color, width=grosor)
            ang = math.atan2(y2 - y1, x2 - x1); L = 14
            for off in (0.45, -0.45):
                ax = x2 - L * math.cos(ang + off); ay = y2 - L * math.sin(ang + off)
                draw.line([(x2, y2), (ax, ay)], fill=color, width=grosor)
            if etiqueta:
                partes = etiqueta.split("\n"); mx, my = (x1 + x2) // 2, (y1 + y2) // 2
                ancho_max = 0
                for p in partes:
                    bb = draw.textbbox((0, 0), p, font=f_arrow)
                    ancho_max = max(ancho_max, bb[2] - bb[0])
                alto_total = len(partes) * 18
                draw.rectangle([mx - ancho_max // 2 - 5, my - alto_total // 2 - 3, mx + ancho_max // 2 + 5, my + alto_total // 2 + 3], fill="#ffffff")
                for i, p in enumerate(partes):
                    bb = draw.textbbox((0, 0), p, font=f_arrow); ww = bb[2] - bb[0]
                    draw.text((mx - ww // 2, my - alto_total // 2 + i * 18), p, fill="#000000", font=f_arrow)
        y1a, y2a = 210, 540
        caja(10, y1a, 260, y2a, "Entorno", ["Personas", "Objetos", "Ambiente físico", "Sistemas externos"], "#c8e6c9", "#4caf50")
        caja(360, y1a, 600, y2a, "Sensores", ["Cámaras", "Micrófonos", "Sensores de", "movimiento", "Otros dispositivos"], "#bbdefb", "#2196f3")
        caja(700, y1a, 940, y2a, "Unidad de\nProcesamiento", ["Preprocesamiento", "Extracción de", "características", "Gestión de datos"], "#e1bee7", "#9c27b0")
        caja(1040, y1a, 1380, y2a, "Inteligencia\nArtificial", ["Machine Learning", "Deep Learning", "Razonamiento", "Toma de decisiones"], "#f8bbd0", "#e91e63")
        y1b, y2b = 660, 900
        caja(575, y1b, 925, y2b, "Base de Datos", ["Almacena información", "Historial de datos", "Entrenamiento de modelos"], "#b2dfdb", "#009688")
        caja(1040, y1b, 1380, y2b, "Actuadores", ["Motores", "Robots", "Pantallas", "Alarmas / Alertas", "Otros dispositivos"], "#fff9c4", "#fbc02d")
        caja(500, 1000, 970, 1230, "Interfaz de Usuario", ["Monitoreo", "Configuración", "Visualización de resultados"], "#cfd8dc", "#607d8b")
        mid1 = (y1a + y2a) // 2
        flecha(260, mid1, 360, mid1, "Datos /\nInformación")
        flecha(600, mid1, 700, mid1, "Datos\nbrutos")
        flecha(940, mid1, 1040, mid1, "Información\nprocesada")
        flecha(1210, y2a, 1210, y1b, "Decisión /\nAcción")
        flecha(790, y2a, 790, y1b, "Datos para\nentrenamiento y\nconsulta", grosor=3)
        flecha(750, y2b, 750, 1000, "Consulta /\nConfiguración", grosor=3)
        draw.line([(1210, y2b), (1210, 1150)], fill="#000000", width=3)
        draw.line([(1210, 1150), (970, 1150)], fill="#000000", width=3)
        draw.polygon([(970, 1150), (984, 1143), (984, 1157)], fill="#000000")
        draw.text((1000, 1120), "Acción en el entorno", fill="#000000", font=f_arrow)
        draw.line([(500, 1150), (135, 1150)], fill="#000000", width=3)
        draw.line([(135, 1150), (135, 540)], fill="#000000", width=3)
        draw.polygon([(135, 540), (128, 554), (142, 554)], fill="#000000")
        draw.text((200, 1160), "Retroalimentación", fill="#000000", font=f_arrow)
        return img

    # ---------- ESTILOS ----------
    def _configurar_estilos(self):
        self.estilo = ttk.Style()
        self.estilo.theme_use("clam")
        self.estilo.configure("TFrame", background="#1e1e2e")
        self.estilo.configure("Sidebar.TFrame", background="#181825")
        self.estilo.configure("Footer.TFrame", background="#11111b")
        self.estilo.configure("TLabel", background="#1e1e2e", foreground="#e0e0e0", font=("Segoe UI", 10))
        self.estilo.configure("Titulo.TLabel", background="#1e1e2e", foreground="#89b4fa", font=("Segoe UI", 16, "bold"))
        self.estilo.configure("Subtitulo.TLabel", background="#181825", foreground="#89b4fa", font=("Segoe UI", 12, "bold"))
        self.estilo.configure("Contador.TLabel", background="#181825", foreground="#a6adc8", font=("Segoe UI", 9, "italic"))
        self.estilo.configure("Estado.TLabel", background="#1e1e2e", foreground="#a6e3a1", font=("Segoe UI", 10, "bold"))
        self.estilo.configure("Desc.TLabel", background="#1e1e2e", foreground="#cdd6f4", font=("Segoe UI", 11, "italic"))
        self.estilo.configure("Zoom.TLabel", background="#1e1e2e", foreground="#a6e3a1", font=("Segoe UI", 10, "bold"))
        self.estilo.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        self.estilo.configure("Edit.TButton", font=("Segoe UI", 10, "bold"), padding=6, width=11)
        self.estilo.configure("Zoom.TButton", font=("Segoe UI", 12, "bold"), padding=4)
        self.estilo.configure("TEntry", padding=4)
        self.estilo.configure("Menu.TButton", font=("Segoe UI", 10, "bold"), padding=8, width=28)
        self.estilo.configure("Prezi.TButton", font=("Segoe UI", 12, "bold"), padding=14, foreground="#1e1e2e", background="#f9e2af")
        self.estilo.configure("Salir.TButton", font=("Segoe UI", 12, "bold"), padding=10, foreground="#ffffff", background="#e64553")
        self.estilo.configure("PDF.TButton", font=("Segoe UI", 11, "bold"), padding=10, foreground="#ffffff", background="#e64553")

    # ---------- UI ----------
    def _construir_ui(self):
        contenedor = ttk.Frame(self.root, style="TFrame")
        contenedor.pack(fill="both", expand=True)
        sidebar = ttk.Frame(contenedor, style="Sidebar.TFrame", width=320)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        ttk.Label(sidebar, text="Menu", style="Subtitulo.TLabel").pack(anchor="w", padx=15, pady=(15, 5))
        marco_vistas = ttk.Frame(sidebar, style="Sidebar.TFrame")
        marco_vistas.pack(fill="x", padx=12, pady=(0, 8))

        ttk.Button(marco_vistas, text="¿Qué es Inteligencia Artificial?", style="Menu.TButton", command=self._vista_inteligencia).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Clasificación Clásica de IA", style="Menu.TButton", command=self._vista_clasificacion).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Línea de Tiempo", style="Menu.TButton", command=self._vista_linea_tiempo).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Glosario de IA", style="Menu.TButton", command=self._vista_glosario).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Inteligencia Artificial", style="Menu.TButton", command=self._vista_ia_usadas).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Ética y Aspectos Sociales", style="Menu.TButton", command=self._vista_etica).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Esquema de Sistema Inteligente", style="Menu.TButton", command=self._vista_esquema).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Reconocimiento de Rostro con IA", style="Menu.TButton", command=self._vista_rostro).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Algoritmos de Búsqueda", style="Menu.TButton", command=self._vista_busqueda).pack(fill="x", pady=2)
        ttk.Button(marco_vistas, text="Infografía de Algoritmos", style="Menu.TButton", command=self._vista_infografia).pack(fill="x", pady=2)

        ttk.Separator(sidebar, orient="horizontal").pack(fill="x", padx=10, pady=8)
        marco_busqueda = ttk.Frame(sidebar, style="Sidebar.TFrame")
        marco_busqueda.pack(fill="x", padx=12, pady=(0, 8))
        ttk.Label(marco_busqueda, text="Buscar:", style="Subtitulo.TLabel").pack(side="left", padx=(0, 5))
        self.var_busqueda = tk.StringVar()
        self.var_busqueda.trace_add("write", lambda *_: self._filtrar())
        ttk.Entry(marco_busqueda, textvariable=self.var_busqueda).pack(side="left", fill="x", expand=True)

        marco_lista = ttk.Frame(sidebar, style="Sidebar.TFrame")
        marco_lista.pack(fill="both", expand=True, padx=8, pady=(0, 10))
        scroll = ttk.Scrollbar(marco_lista, orient="vertical")
        scroll.pack(side="right", fill="y")
        self.lista = tk.Listbox(marco_lista, yscrollcommand=scroll.set, bg="#11111b", fg="#cdd6f4", selectbackground="#89b4fa", selectforeground="#1e1e2e", activestyle="none", borderwidth=0, highlightthickness=0, font=("Segoe UI", 10))
        self.lista.pack(side="left", fill="both", expand=True)
        scroll.config(command=self.lista.yview)
        self.lista.bind("<<ListboxSelect>>", self._seleccionar)
        self.contador = ttk.Label(sidebar, text="", style="Contador.TLabel")
        self.contador.pack(anchor="w", padx=15, pady=(0, 10))

        panel = ttk.Frame(contenedor, style="TFrame")
        panel.pack(side="right", fill="both", expand=True, padx=20, pady=15)
        self.lbl_titulo = ttk.Label(panel, text="¿Qué es Inteligencia Artificial?", style="Titulo.TLabel")
        self.lbl_titulo.pack(anchor="w")
        ttk.Separator(panel, orient="horizontal").pack(fill="x", pady=(8, 10))
        self.marco_contenido = ttk.Frame(panel, style="TFrame")
        self.marco_contenido.pack(fill="both", expand=True)

        # ---- Vista GLOSARIO ----
        self.marco_texto_view = ttk.Frame(self.marco_contenido, style="TFrame")
        self.lbl_termino = tk.Label(self.marco_texto_view, text="Selecciona un termino", bg="#1e1e2e", fg="#f9e2af", font=("Segoe UI", 15, "bold"), wraplength=900, justify="left", anchor="w")
        self.lbl_termino.pack(anchor="w", fill="x", pady=(0, 10))
        marco_txt = ttk.Frame(self.marco_texto_view, style="TFrame")
        marco_txt.pack(fill="both", expand=True)
        scroll_txt = ttk.Scrollbar(marco_txt, orient="vertical")
        scroll_txt.pack(side="right", fill="y")
        self.txt_definicion = tk.Text(marco_txt, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 12), borderwidth=0, padx=18, pady=18, relief="flat", yscrollcommand=scroll_txt.set)
        self.txt_definicion.pack(side="left", fill="both", expand=True)
        scroll_txt.config(command=self.txt_definicion.yview)
        self.txt_definicion.config(state="disabled")

        # ---- Vista CLASIFICACIÓN ----
        self.marco_imagen_view = ttk.Frame(self.marco_contenido, style="TFrame")
        barra_zoom = ttk.Frame(self.marco_imagen_view, style="TFrame")
        barra_zoom.pack(fill="x", pady=(0, 6))
        ttk.Label(barra_zoom, text="Zoom:", style="Zoom.TLabel").pack(side="left", padx=(0, 6))
        ttk.Button(barra_zoom, text="+", width=3, style="Zoom.TButton", command=self._zoom_in).pack(side="left", padx=2)
        ttk.Button(barra_zoom, text="-", width=3, style="Zoom.TButton", command=self._zoom_out).pack(side="left", padx=2)
        ttk.Button(barra_zoom, text="100%", style="Zoom.TButton", command=self._zoom_reset).pack(side="left", padx=6)
        ttk.Button(barra_zoom, text="Ajustar", style="Zoom.TButton", command=self._zoom_fit).pack(side="left", padx=2)
        self.lbl_zoom = ttk.Label(barra_zoom, text="100%", style="Zoom.TLabel")
        self.lbl_zoom.pack(side="left", padx=10)
        ttk.Label(barra_zoom, text="(rueda del mouse y arrastra para mover)", style="Contador.TLabel").pack(side="right")
        self.marco_foto = tk.Frame(self.marco_imagen_view, bg="#181825", highlightthickness=0, bd=0)
        self.marco_foto.pack(fill="both", expand=True)
        self.lbl_imagen_grande = tk.Label(self.marco_foto, text="Selecciona una categoria para ver la imagen", bg="#181825", fg="#6c7086", font=("Segoe UI", 13, "italic"), anchor="center", justify="center")
        self.lbl_imagen_grande.pack(expand=True, fill="both")
        self.lbl_desc_categoria = ttk.Label(self.marco_imagen_view, text="", style="Desc.TLabel", wraplength=900, justify="left", anchor="w")
        self.lbl_desc_categoria.pack(fill="x", pady=(10, 0))
        self.lbl_imagen_grande.bind("<Configure>", self._on_resize_imagen)
        self.lbl_imagen_grande.bind("<MouseWheel>", self._on_wheel)
        self.lbl_imagen_grande.bind("<Button-4>",   self._on_wheel_linux)
        self.lbl_imagen_grande.bind("<Button-5>",   self._on_wheel_linux)
        self.lbl_imagen_grande.bind("<ButtonPress-1>",   self._on_drag_start)
        self.lbl_imagen_grande.bind("<B1-Motion>",       self._on_drag_move)
        self.lbl_imagen_grande.bind("<ButtonRelease-1>", self._on_drag_end)
        self.lbl_imagen_grande.bind("<Enter>", lambda e: self.lbl_imagen_grande.config(cursor="fleur"))
        self.lbl_imagen_grande.bind("<Leave>", lambda e: self.lbl_imagen_grande.config(cursor=""))

        # ---- Vista IA MÁS USADAS ----
        self.marco_ia_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_ia_view, text="Las IA mas utilizadas en 2026", style="Titulo.TLabel").pack(anchor="w", pady=(0, 10))
        ttk.Label(self.marco_ia_view, text="Haz clic en el nombre o enlace para abrir su sitio web oficial.", style="Desc.TLabel").pack(anchor="w", pady=(0, 15))
        marco_ia_scroll = ttk.Frame(self.marco_ia_view, style="TFrame")
        marco_ia_scroll.pack(fill="both", expand=True)
        scroll_ia = ttk.Scrollbar(marco_ia_scroll, orient="vertical")
        scroll_ia.pack(side="right", fill="y")
        self.txt_ia = tk.Text(marco_ia_scroll, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, padx=20, pady=20, relief="flat", yscrollcommand=scroll_ia.set, cursor="arrow")
        self.txt_ia.pack(side="left", fill="both", expand=True)
        scroll_ia.config(command=self.txt_ia.yview)
        self.txt_ia.tag_configure("nombre", foreground="#f9e2af", font=("Segoe UI", 12, "bold"))
        self.txt_ia.tag_configure("url", foreground="#89b4fa", font=("Segoe UI", 10, "underline"))
        self.txt_ia.tag_configure("desc", foreground="#a6adc8", font=("Segoe UI", 10, "italic"))
        self.txt_ia.tag_configure("sep", foreground="#313244")
        self.txt_ia.tag_bind("url", "<Button-1>", self._abrir_enlace)
        self.txt_ia.tag_bind("url", "<Enter>", lambda e: self.txt_ia.config(cursor="hand2"))
        self.txt_ia.tag_bind("url", "<Leave>", lambda e: self.txt_ia.config(cursor="arrow"))
        self._llenar_ia_usadas()
        self.txt_ia.config(state="disabled")

        # ---- Vista ¿QUÉ ES INTELIGENCIA? ----
        self.marco_int_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_int_view, text="¿Qué es Inteligencia?", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_int_view, text="Origen, áreas del conocimiento y definición de la Inteligencia Artificial", style="Desc.TLabel").pack(anchor="w", pady=(0, 15))
        marco_int_scroll = ttk.Frame(self.marco_int_view, style="TFrame")
        marco_int_scroll.pack(fill="both", expand=True)
        scroll_int = ttk.Scrollbar(marco_int_scroll, orient="vertical")
        scroll_int.pack(side="right", fill="y")
        self.txt_int = tk.Text(marco_int_scroll, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, padx=25, pady=20, relief="flat", yscrollcommand=scroll_int.set, cursor="arrow")
        self.txt_int.pack(side="left", fill="both", expand=True)
        scroll_int.config(command=self.txt_int.yview)
        self.txt_int.tag_configure("intro", foreground="#cdd6f4", font=("Segoe UI", 11, "italic"), spacing1=4, spacing3=12)
        self.txt_int.tag_configure("h1", foreground="#89b4fa", font=("Segoe UI", 14, "bold"), spacing1=15, spacing3=8)
        self.txt_int.tag_configure("sub", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=6, spacing3=4)
        self.txt_int.tag_configure("bul", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=40, lmargin2=55, spacing3=2)
        self.txt_int.tag_configure("area", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=10, spacing3=2)
        self.txt_int.tag_configure("areatxt", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=25, lmargin2=25, spacing3=8)
        self.txt_int.tag_configure("def", foreground="#a6e3a1", font=("Segoe UI", 12, "italic"), lmargin1=15, lmargin2=15, spacing1=10, spacing3=6)
        self._llenar_inteligencia()
        self.txt_int.config(state="disabled")

        # ---- Vista ÉTICA ----
        self.marco_etica_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_etica_view, text="Ética y Aspectos Sociales de la Inteligencia Artificial", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_etica_view, text="Ensayo sobre los principios morales, los riesgos sociales y los desafíos regulatorios de la IA", style="Desc.TLabel").pack(anchor="w", pady=(0, 15))
        marco_etica_scroll = ttk.Frame(self.marco_etica_view, style="TFrame")
        marco_etica_scroll.pack(fill="both", expand=True)
        scroll_etica = ttk.Scrollbar(marco_etica_scroll, orient="vertical")
        scroll_etica.pack(side="right", fill="y")
        self.txt_etica = tk.Text(marco_etica_scroll, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, padx=25, pady=20, relief="flat", yscrollcommand=scroll_etica.set, cursor="arrow")
        self.txt_etica.pack(side="left", fill="both", expand=True)
        scroll_etica.config(command=self.txt_etica.yview)
        self.txt_etica.tag_configure("intro", foreground="#cdd6f4", font=("Segoe UI", 11, "italic"), spacing1=4, spacing3=12)
        self.txt_etica.tag_configure("h1", foreground="#89b4fa", font=("Segoe UI", 14, "bold"), spacing1=15, spacing3=8)
        self.txt_etica.tag_configure("sub", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=6, spacing3=4)
        self.txt_etica.tag_configure("bul", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=40, lmargin2=55, spacing3=2)
        self.txt_etica.tag_configure("area", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=10, spacing3=2)
        self.txt_etica.tag_configure("areatxt", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=25, lmargin2=25, spacing3=8)
        self.txt_etica.tag_configure("def", foreground="#a6e3a1", font=("Segoe UI", 12, "italic"), lmargin1=15, lmargin2=15, spacing1=10, spacing3=6)
        self._llenar_etica()
        self.txt_etica.config(state="disabled")

        # ---- Vista LÍNEA DE TIEMPO ----
        self.marco_tiempo_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_tiempo_view, text="Línea de Tiempo de la Inteligencia Artificial", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_tiempo_view, text="Desde Aristóteles (380 a.C.) hasta la IA multimodal (2025)", style="Desc.TLabel").pack(anchor="w", pady=(0, 12))
        ttk.Button(self.marco_tiempo_view, text="  ▶  ABRIR PRESENTACIÓN INTERACTIVA (PREZI)  ◀  ", style="Prezi.TButton", command=self._abrir_prezi).pack(fill="x", pady=(0, 18))
        marco_tiempo_scroll = ttk.Frame(self.marco_tiempo_view, style="TFrame")
        marco_tiempo_scroll.pack(fill="both", expand=True)
        scroll_tiempo = ttk.Scrollbar(marco_tiempo_scroll, orient="vertical")
        scroll_tiempo.pack(side="right", fill="y")
        self.txt_tiempo = tk.Text(marco_tiempo_scroll, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, padx=25, pady=20, relief="flat", yscrollcommand=scroll_tiempo.set, cursor="arrow")
        self.txt_tiempo.pack(side="left", fill="both", expand=True)
        scroll_tiempo.config(command=self.txt_tiempo.yview)
        self.txt_tiempo.tag_configure("anio", foreground="#f9e2af", font=("Segoe UI", 15, "bold"), spacing1=18, spacing3=2)
        self.txt_tiempo.tag_configure("titulo", foreground="#89b4fa", font=("Segoe UI", 12, "bold"), spacing1=2, spacing3=2)
        self.txt_tiempo.tag_configure("desc", foreground="#cdd6f4", font=("Segoe UI", 11), lmargin1=35, lmargin2=35, spacing3=10)
        self.txt_tiempo.tag_configure("linea", foreground="#45475a", font=("Consolas", 9), spacing1=2, spacing3=2)
        self.txt_tiempo.tag_configure("vineta", foreground="#f9e2af", font=("Segoe UI", 14, "bold"))
        self._llenar_linea_tiempo()
        self.txt_tiempo.config(state="disabled")

        # ---- Vista ESQUEMA ----
        self.marco_esquema_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_esquema_view, text="Esquema de un Sistema Inteligente", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_esquema_view, text="Componentes, flujo de información y ciclo de realimentación", style="Desc.TLabel").pack(anchor="w", pady=(0, 12))
        barra_zoom_esq = ttk.Frame(self.marco_esquema_view, style="TFrame")
        barra_zoom_esq.pack(fill="x", pady=(0, 6))
        ttk.Label(barra_zoom_esq, text="Zoom:", style="Zoom.TLabel").pack(side="left", padx=(0, 6))
        ttk.Button(barra_zoom_esq, text="+", width=3, style="Zoom.TButton", command=self._zoom_esquema_in).pack(side="left", padx=2)
        ttk.Button(barra_zoom_esq, text="-", width=3, style="Zoom.TButton", command=self._zoom_esquema_out).pack(side="left", padx=2)
        ttk.Button(barra_zoom_esq, text="100%", style="Zoom.TButton", command=self._zoom_esquema_reset).pack(side="left", padx=6)
        self.lbl_zoom_esq = ttk.Label(barra_zoom_esq, text="100%", style="Zoom.TLabel")
        self.lbl_zoom_esq.pack(side="left", padx=10)
        self.marco_foto_esq = tk.Frame(self.marco_esquema_view, bg="#181825", highlightthickness=0, bd=0)
        self.marco_foto_esq.pack(fill="both", expand=True)
        self.lbl_esquema = tk.Label(self.marco_foto_esq, bg="#181825", text="Cargando esquema...", fg="#6c7086", font=("Segoe UI", 13, "italic"))
        self.lbl_esquema.pack(expand=True, fill="both")
        self.lbl_esquema.bind("<Configure>", self._on_resize_esquema)

        # ---- Vista RECONOCIMIENTO DE ROSTRO ----
        self.marco_rostro_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_rostro_view, text="Reconocimiento de Rostro con Inteligencia Artificial", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_rostro_view, text="Flujo de un sistema de reconocimiento facial paso a paso", style="Desc.TLabel").pack(anchor="w", pady=(0, 12))
        barra_zoom_rostro = ttk.Frame(self.marco_rostro_view, style="TFrame")
        barra_zoom_rostro.pack(fill="x", pady=(0, 6))
        ttk.Label(barra_zoom_rostro, text="Zoom:", style="Zoom.TLabel").pack(side="left", padx=(0, 6))
        ttk.Button(barra_zoom_rostro, text="+", width=3, style="Zoom.TButton", command=self._zoom_rostro_in).pack(side="left", padx=2)
        ttk.Button(barra_zoom_rostro, text="-", width=3, style="Zoom.TButton", command=self._zoom_rostro_out).pack(side="left", padx=2)
        ttk.Button(barra_zoom_rostro, text="100%", style="Zoom.TButton", command=self._zoom_rostro_reset).pack(side="left", padx=6)
        self.lbl_zoom_rostro = ttk.Label(barra_zoom_rostro, text="100%", style="Zoom.TLabel")
        self.lbl_zoom_rostro.pack(side="left", padx=10)
        self.marco_foto_rostro = tk.Frame(self.marco_rostro_view, bg="#181825", highlightthickness=0, bd=0)
        self.marco_foto_rostro.pack(fill="both", expand=True)
        self.lbl_rostro = tk.Label(self.marco_foto_rostro, bg="#181825", text="Cargando imagen...", fg="#6c7086", font=("Segoe UI", 13, "italic"))
        self.lbl_rostro.pack(expand=True, fill="both")
        self.lbl_rostro.bind("<Configure>", self._on_resize_rostro)

        # ---- Vista ALGORITMOS DE BÚSQUEDA ----
        self.marco_busqueda_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_busqueda_view, text="Algoritmos de Búsqueda en Inteligencia Artificial", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_busqueda_view, text="Definición, elementos, ejemplo paso a paso y clasificación de los algoritmos de búsqueda", style="Desc.TLabel").pack(anchor="w", pady=(0, 15))
        marco_bus_scroll = ttk.Frame(self.marco_busqueda_view, style="TFrame")
        marco_bus_scroll.pack(fill="both", expand=True)
        scroll_bus = ttk.Scrollbar(marco_bus_scroll, orient="vertical")
        scroll_bus.pack(side="right", fill="y")
        self.txt_busqueda = tk.Text(marco_bus_scroll, wrap="word", bg="#181825", fg="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, padx=25, pady=20, relief="flat", yscrollcommand=scroll_bus.set, cursor="arrow")
        self.txt_busqueda.pack(side="left", fill="both", expand=True)
        scroll_bus.config(command=self.txt_busqueda.yview)
        self.txt_busqueda.tag_configure("intro", foreground="#cdd6f4", font=("Segoe UI", 11, "italic"), spacing1=4, spacing3=12)
        self.txt_busqueda.tag_configure("h1", foreground="#89b4fa", font=("Segoe UI", 14, "bold"), spacing1=15, spacing3=8)
        self.txt_busqueda.tag_configure("sub", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=6, spacing3=4)
        self.txt_busqueda.tag_configure("bul", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=40, lmargin2=55, spacing3=2)
        self.txt_busqueda.tag_configure("area", foreground="#f9e2af", font=("Segoe UI", 12, "bold"), spacing1=10, spacing3=2)
        self.txt_busqueda.tag_configure("areatxt", foreground="#e0e0e0", font=("Segoe UI", 11), lmargin1=25, lmargin2=25, spacing3=8)
        self.txt_busqueda.tag_configure("def", foreground="#a6e3a1", font=("Segoe UI", 12, "italic"), lmargin1=15, lmargin2=15, spacing1=10, spacing3=6)
        self._llenar_busqueda()
        self.txt_busqueda.config(state="disabled")

        # ---- Vista INFOGRAFÍA ----
        self.marco_infografia_view = ttk.Frame(self.marco_contenido, style="TFrame")
        ttk.Label(self.marco_infografia_view, text="Infografía: Clasificación de Algoritmos de Búsqueda", style="Titulo.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(self.marco_infografia_view, text="Resumen visual de los tipos, elementos y características de los algoritmos.", style="Desc.TLabel").pack(anchor="w", pady=(0, 12))
        
        # Botón para abrir el PDF arriba de la imagen
        marco_botones_info = ttk.Frame(self.marco_infografia_view, style="TFrame")
        marco_botones_info.pack(fill="x", pady=(0, 10))
        ttk.Button(marco_botones_info, text="📄  ABRIR INFOGRAFÍA EN PDF (Pantalla Completa)  📄", style="PDF.TButton", command=self._abrir_pdf_infografia).pack(fill="x")

        barra_zoom_info = ttk.Frame(self.marco_infografia_view, style="TFrame")
        barra_zoom_info.pack(fill="x", pady=(0, 6))
        ttk.Label(barra_zoom_info, text="Zoom:", style="Zoom.TLabel").pack(side="left", padx=(0, 6))
        ttk.Button(barra_zoom_info, text="+", width=3, style="Zoom.TButton", command=self._zoom_infografia_in).pack(side="left", padx=2)
        ttk.Button(barra_zoom_info, text="-", width=3, style="Zoom.TButton", command=self._zoom_infografia_out).pack(side="left", padx=2)
        ttk.Button(barra_zoom_info, text="100%", style="Zoom.TButton", command=self._zoom_infografia_reset).pack(side="left", padx=6)
        self.lbl_zoom_infografia = ttk.Label(barra_zoom_info, text="100%", style="Zoom.TLabel")
        self.lbl_zoom_infografia.pack(side="left", padx=10)
        self.marco_foto_infografia = tk.Frame(self.marco_infografia_view, bg="#181825", highlightthickness=0, bd=0)
        self.marco_foto_infografia.pack(fill="both", expand=True)
        self.lbl_infografia = tk.Label(self.marco_foto_infografia, bg="#181825", text="Cargando infografía...", fg="#6c7086", font=("Segoe UI", 13, "italic"))
        self.lbl_infografia.pack(expand=True, fill="both")
        self.lbl_infografia.bind("<Configure>", self._on_resize_infografia)

        # ---- BARRA DE EDICIÓN ----
        barra_edit = ttk.Frame(panel, style="TFrame")
        barra_edit.pack(fill="x", pady=(10, 4))
        ttk.Button(barra_edit, text="▲ Subir", style="Edit.TButton", command=self._mover_arriba).pack(side="left", padx=(0, 4))
        ttk.Button(barra_edit, text="▼ Bajar", style="Edit.TButton", command=self._mover_abajo).pack(side="left", padx=(0, 4))
        ttk.Button(barra_edit, text="✏ Editar", style="Edit.TButton", command=self._editar_actual).pack(side="left", padx=(0, 4))
        ttk.Button(barra_edit, text="＋ Añadir", style="Edit.TButton", command=self._anadir_actual).pack(side="left", padx=(0, 4))
        ttk.Button(barra_edit, text="🗑 Eliminar", style="Edit.TButton", command=self._eliminar_actual).pack(side="left", padx=(0, 4))
        self.lbl_estado = ttk.Label(barra_edit, text="", style="Estado.TLabel")
        self.lbl_estado.pack(side="left", padx=10)
        ttk.Button(barra_edit, text="↺ Restaurar todo", command=self._restaurar_todo).pack(side="right")

        # ---- BARRA DE SALIR ----
        barra_salir = tk.Frame(panel, bg="#11111b", height=70)
        barra_salir.pack(fill="x", pady=(6, 0))
        barra_salir.pack_propagate(False)
        ttk.Button(barra_salir, text="◀ Anterior", command=self._anterior).pack(side="left", padx=(10, 4), pady=12)
        ttk.Button(barra_salir, text="Siguiente ▶", command=self._siguiente).pack(side="left", padx=4, pady=12)
        ttk.Button(barra_salir, text="🎲 Aleatorio", command=self._aleatorio).pack(side="left", padx=4, pady=12)
        ttk.Button(barra_salir, text="  ✖  SALIR DEL PROGRAMA  ", style="Salir.TButton", command=self._salir).pack(side="right", padx=15, pady=8)

        # Arrancar
        self.lbl_titulo.config(text="¿Qué es Inteligencia Artificial?")
        self.marco_int_view.pack(fill="both", expand=True)
        self._cargar_lista([
            "¿Qué es Inteligencia?",
            "Áreas del conocimiento que dieron origen a la IA",
            "Inteligencia Artificial"
        ])
        self.contador.config(text="3 secciones")

    # ---------- SALIR ----------
    def _salir(self):
        try:
            guardar_datos_actuales()
        except Exception:
            pass
        self.root.destroy()

    # ---------- DIÁLOGO GENÉRICO DE EDICIÓN ----------
    def _dialogo_editar(self, titulo_ventana, campos):
        resultado = {"ok": False, "valores": None}
        dlg = tk.Toplevel(self.root)
        dlg.title(titulo_ventana)
        dlg.configure(bg="#1e1e2e")
        dlg.geometry("680x560")
        dlg.transient(self.root)
        dlg.grab_set()
        frame = tk.Frame(dlg, bg="#1e1e2e")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        widgets = []
        for etiqueta, valor, altura in campos:
            tk.Label(frame, text=etiqueta, bg="#1e1e2e", fg="#f9e2af", font=("Segoe UI", 10, "bold"), anchor="w").pack(fill="x", pady=(6, 2))
            if altura <= 1:
                var = tk.StringVar(value=str(valor))
                ent = tk.Entry(frame, textvariable=var, bg="#181825", fg="#e0e0e0", insertbackground="#e0e0e0", font=("Segoe UI", 11), borderwidth=0)
                ent.pack(fill="x", ipady=6)
                widgets.append(("entry", var, ent))
            else:
                txt = tk.Text(frame, height=altura, bg="#181825", fg="#e0e0e0", insertbackground="#e0e0e0", font=("Segoe UI", 11), borderwidth=0, wrap="word", padx=8, pady=6)
                txt.pack(fill="both", expand=True)
                txt.insert("1.0", str(valor))
                widgets.append(("text", None, txt))
        def aceptar():
            vals = []
            for tipo, var, w in widgets:
                if tipo == "entry":
                    vals.append(var.get())
                else:
                    vals.append(w.get("1.0", "end-1c"))
            resultado["ok"] = True
            resultado["valores"] = vals
            dlg.destroy()
        def cancelar():
            dlg.destroy()
        btns = tk.Frame(dlg, bg="#1e1e2e")
        btns.pack(fill="x", padx=20, pady=(0, 20))
        ttk.Button(btns, text="Guardar", command=aceptar).pack(side="right", padx=(6, 0))
        ttk.Button(btns, text="Cancelar", command=cancelar).pack(side="right")
        dlg.wait_window()
        return resultado["valores"] if resultado["ok"] else None

    # ---------- MOVER ----------
    def _mover_arriba(self):
        sel = self.lista.curselection()
        if not sel or sel[0] == 0: return
        idx = sel[0]
        self._intercambiar(idx, idx - 1)
        self.lista.selection_clear(0, tk.END)
        self.lista.selection_set(idx - 1)
        self.lista.see(idx - 1)
        self._seleccionar()
        self._guardar()

    def _mover_abajo(self):
        sel = self.lista.curselection()
        if not sel: return
        idx = sel[0]
        if idx >= len(self._items_actuales) - 1: return
        self._intercambiar(idx, idx + 1)
        self.lista.selection_clear(0, tk.END)
        self.lista.selection_set(idx + 1)
        self.lista.see(idx + 1)
        self._seleccionar()
        self._guardar()

    def _intercambiar(self, i, j):
        if self.vista_actual == "glosario":
            terminos[i], terminos[j] = terminos[j], terminos[i]
            self._reconstruir_orden_glosario()
            self._cargar_lista(terminos)
        elif self.vista_actual == "clasificacion":
            claves = list(clasificacion.keys())
            claves[i], claves[j] = claves[j], claves[i]
            self._reconstruir_orden_dict(clasificacion, claves)
            self._cargar_lista(claves)
        elif self.vista_actual == "ia_usadas":
            ia_mas_usadas[i], ia_mas_usadas[j] = ia_mas_usadas[j], ia_mas_usadas[i]
            self._llenar_ia_usadas()
            self._cargar_lista([x["nombre"] for x in ia_mas_usadas])
        elif self.vista_actual == "linea_tiempo":
            linea_tiempo[i], linea_tiempo[j] = linea_tiempo[j], linea_tiempo[i]
            self._llenar_linea_tiempo()
            self._cargar_lista([a for a, _, _ in linea_tiempo])
        elif self.vista_actual == "inteligencia":
            secs = self._secciones_int()
            if i < len(secs) and j < len(secs):
                self._intercambiar_secciones(secs, i, j)
                self._llenar_inteligencia()
                self._vista_inteligencia()
        elif self.vista_actual == "etica":
            secs = self._secciones_etica()
            if i < len(secs) and j < len(secs):
                self._intercambiar_secciones_etica(secs, i, j)
                self._llenar_etica()
                self._vista_etica()
        elif self.vista_actual == "busqueda":
            secs = self._secciones_busqueda()
            if i < len(secs) and j < len(secs):
                self._intercambiar_secciones_busqueda(secs, i, j)
                self._llenar_busqueda()
                self._vista_busqueda()

    def _reconstruir_orden_glosario(self):
        items = [(k, glosario[k]) for k in terminos if k in glosario]
        glosario.clear()
        for k, v in items:
            glosario[k] = v

    def _reconstruir_orden_dict(self, d, claves):
        items = [(k, d[k]) for k in claves if k in d]
        d.clear()
        for k, v in items:
            d[k] = v

    def _secciones_int(self):
        secs = []; i = 0; n = len(contenido_inteligencia)
        while i < n:
            tipo, titulo, _ = contenido_inteligencia[i]
            if tipo == "h1":
                j = i + 1
                while j < n and contenido_inteligencia[j][0] != "h1": j += 1
                secs.append((i, j, titulo)); i = j
            else: i += 1
        return secs

    def _secciones_etica(self):
        secs = []; i = 0; n = len(contenido_etica)
        while i < n:
            tipo, titulo, _ = contenido_etica[i]
            if tipo == "h1":
                j = i + 1
                while j < n and contenido_etica[j][0] != "h1": j += 1
                secs.append((i, j, titulo)); i = j
            else: i += 1
        return secs

    def _secciones_busqueda(self):
        secs = []; i = 0; n = len(contenido_busqueda)
        while i < n:
            tipo, titulo, _ = contenido_busqueda[i]
            if tipo == "h1":
                j = i + 1
                while j < n and contenido_busqueda[j][0] != "h1": j += 1
                secs.append((i, j, titulo)); i = j
            else: i += 1
        return secs

    def _intercambiar_secciones(self, secs, i, j):
        lista = list(contenido_inteligencia)
        ini_i, fin_i, _ = secs[i]; ini_j, fin_j, _ = secs[j]
        bloque_i = lista[ini_i:fin_i]; bloque_j = lista[ini_j:fin_j]
        nueva = []
        for k in range(len(secs)):
            if k == i: nueva.extend(bloque_j)
            elif k == j: nueva.extend(bloque_i)
            else:
                ini_k, fin_k, _ = secs[k]; nueva.extend(lista[ini_k:fin_k])
        prefijo = lista[:secs[0][0]]
        contenido_inteligencia.clear()
        contenido_inteligencia.extend(prefijo + nueva)

    def _intercambiar_secciones_etica(self, secs, i, j):
        lista = list(contenido_etica)
        ini_i, fin_i, _ = secs[i]; ini_j, fin_j, _ = secs[j]
        bloque_i = lista[ini_i:fin_i]; bloque_j = lista[ini_j:fin_j]
        nueva = []
        for k in range(len(secs)):
            if k == i: nueva.extend(bloque_j)
            elif k == j: nueva.extend(bloque_i)
            else:
                ini_k, fin_k, _ = secs[k]; nueva.extend(lista[ini_k:fin_k])
        prefijo = lista[:secs[0][0]]
        contenido_etica.clear()
        contenido_etica.extend(prefijo + nueva)

    def _intercambiar_secciones_busqueda(self, secs, i, j):
        lista = list(contenido_busqueda)
        ini_i, fin_i, _ = secs[i]; ini_j, fin_j, _ = secs[j]
        bloque_i = lista[ini_i:fin_i]; bloque_j = lista[ini_j:fin_j]
        nueva = []
        for k in range(len(secs)):
            if k == i: nueva.extend(bloque_j)
            elif k == j: nueva.extend(bloque_i)
            else:
                ini_k, fin_k, _ = secs[k]; nueva.extend(lista[ini_k:fin_k])
        prefijo = lista[:secs[0][0]]
        contenido_busqueda.clear()
        contenido_busqueda.extend(prefijo + nueva)

    # ---------- EDITAR ----------
    def _editar_actual(self):
        sel = self.lista.curselection()
        if not sel: return
        item = self._items_actuales[sel[0]]
        if self.vista_actual == "glosario": self._editar_glosario(item)
        elif self.vista_actual == "clasificacion": self._editar_clasificacion(item)
        elif self.vista_actual == "ia_usadas": self._editar_ia(item)
        elif self.vista_actual == "inteligencia": self._editar_inteligencia()
        elif self.vista_actual == "linea_tiempo": self._editar_linea(sel[0])
        elif self.vista_actual == "etica": self._editar_etica()
        elif self.vista_actual == "busqueda": self._editar_busqueda()

    def _editar_glosario(self, termino):
        if termino not in glosario: return
        vals = self._dialogo_editar(f"Editar: {termino}", [("Término", termino, 1), ("Definición", glosario[termino], 12)])
        if not vals: return
        nuevo_termino, nueva_def = vals
        if nuevo_termino != termino:
            del glosario[termino]
            glosario[nuevo_termino] = nueva_def
            i = terminos.index(termino)
            terminos[i] = nuevo_termino
        else:
            glosario[termino] = nueva_def
        self._cargar_lista(terminos)
        self._mostrar_termino(nuevo_termino)
        self._guardar()

    def _editar_clasificacion(self, categoria):
        if categoria not in clasificacion: return
        info = clasificacion[categoria]
        vals = self._dialogo_editar(f"Editar: {categoria}", [("Categoría", categoria, 1), ("Nombre de la imagen", info.get("imagen", ""), 1), ("Descripción", info.get("descripcion", ""), 6)])
        if not vals: return
        nuevo_cat, nueva_img, nueva_desc = vals
        if nuevo_cat != categoria:
            del clasificacion[categoria]
            clasificacion[nuevo_cat] = {"imagen": nueva_img, "descripcion": nueva_desc}
        else:
            clasificacion[categoria]["imagen"] = nueva_img
            clasificacion[categoria]["descripcion"] = nueva_desc
        self._vista_clasificacion()
        self._guardar()

    def _editar_ia(self, nombre):
        item = next((x for x in ia_mas_usadas if x["nombre"] == nombre), None)
        if not item: return
        vals = self._dialogo_editar(f"Editar: {nombre}", [("Nombre", item["nombre"], 1), ("URL", item["url"], 1), ("Descripción", item["desc"], 4)])
        if not vals: return
        item["nombre"], item["url"], item["desc"] = vals
        self._llenar_ia_usadas()
        self._cargar_lista([x["nombre"] for x in ia_mas_usadas])
        self._guardar()

    def _editar_linea(self, idx):
        if idx < 0 or idx >= len(linea_tiempo): return
        evento = linea_tiempo[idx]
        vals = self._dialogo_editar(f"Editar evento #{idx + 1}", [("Año", evento[0], 1), ("Título", evento[1], 1), ("Descripción", evento[2], 6)])
        if not vals: return
        linea_tiempo[idx] = tuple(vals)
        self._llenar_linea_tiempo()
        self._cargar_lista([a for a, _, _ in linea_tiempo])
        self._guardar()

    def _editar_inteligencia(self):
        lineas = []
        for tipo, tit, cont in contenido_inteligencia:
            tit_l  = tit.replace("|", "¦").replace("\n", " ")
            cont_l = cont.replace("|", "¦").replace("\n", " ")
            lineas.append(f"{tipo}|{tit_l}|{cont_l}")
        texto_inicial = "\n".join(lineas)
        vals = self._dialogo_editar("Editar todo el contenido de ¿Qué es Inteligencia?", [("Formato: tipo|titulo|contenido  (tipos: intro,h1,sub,bul,area,def)", texto_inicial, 20)])
        if not vals: return
        nueva = []
        for linea in vals[0].split("\n"):
            if not linea.strip(): continue
            partes = linea.split("|", 2)
            if len(partes) != 3: continue
            tipo, tit, cont = partes
            nueva.append((tipo.strip(), tit.replace("¦", "|").strip(), cont.replace("¦", "|").strip()))
        contenido_inteligencia.clear()
        contenido_inteligencia.extend(nueva)
        self._llenar_inteligencia()
        self._vista_inteligencia()
        self._guardar()

    def _editar_etica(self):
        lineas = []
        for tipo, tit, cont in contenido_etica:
            tit_l  = tit.replace("|", "¦").replace("\n", " ")
            cont_l = cont.replace("|", "¦").replace("\n", " ")
            lineas.append(f"{tipo}|{tit_l}|{cont_l}")
        texto_inicial = "\n".join(lineas)
        vals = self._dialogo_editar("Editar el Ensayo de Ética y Aspectos Sociales", [("Formato: tipo|titulo|contenido  (tipos: intro,h1,sub,bul,area,def)", texto_inicial, 22)])
        if not vals: return
        nueva = []
        for linea in vals[0].split("\n"):
            if not linea.strip(): continue
            partes = linea.split("|", 2)
            if len(partes) != 3: continue
            tipo, tit, cont = partes
            nueva.append((tipo.strip(), tit.replace("¦", "|").strip(), cont.replace("¦", "|").strip()))
        contenido_etica.clear()
        contenido_etica.extend(nueva)
        self._llenar_etica()
        self._vista_etica()
        self._guardar()

    def _editar_busqueda(self):
        lineas = []
        for tipo, tit, cont in contenido_busqueda:
            tit_l  = tit.replace("|", "¦").replace("\n", " ")
            cont_l = cont.replace("|", "¦").replace("\n", " ")
            lineas.append(f"{tipo}|{tit_l}|{cont_l}")
        texto_inicial = "\n".join(lineas)
        vals = self._dialogo_editar("Editar Algoritmos de Búsqueda", [("Formato: tipo|titulo|contenido  (tipos: intro,h1,sub,bul,area,def)", texto_inicial, 22)])
        if not vals: return
        nueva = []
        for linea in vals[0].split("\n"):
            if not linea.strip(): continue
            partes = linea.split("|", 2)
            if len(partes) != 3: continue
            tipo, tit, cont = partes
            nueva.append((tipo.strip(), tit.replace("¦", "|").strip(), cont.replace("¦", "|").strip()))
        contenido_busqueda.clear()
        contenido_busqueda.extend(nueva)
        self._llenar_busqueda()
        self._vista_busqueda()
        self._guardar()

    # ---------- AÑADIR ----------
    def _anadir_actual(self):
        if self.vista_actual == "glosario":
            vals = self._dialogo_editar("Nuevo término", [("Término", "", 1), ("Definición", "", 10)])
            if not vals: return
            t, d = vals
            if not t.strip(): return
            glosario[t] = d; terminos.append(t)
            self._cargar_lista(terminos); self._mostrar_termino(t)
            self._guardar()
        elif self.vista_actual == "clasificacion":
            vals = self._dialogo_editar("Nueva categoría", [("Categoría", "", 1), ("Nombre de imagen", "tesla.png", 1), ("Descripción", "", 4)])
            if not vals: return
            c, img, d = vals
            if not c.strip(): return
            clasificacion[c] = {"imagen": img, "descripcion": d}
            self._vista_clasificacion(); self._guardar()
        elif self.vista_actual == "ia_usadas":
            vals = self._dialogo_editar("Nueva IA", [("Nombre", "", 1), ("URL", "https://", 1), ("Descripción", "", 4)])
            if not vals: return
            n, u, d = vals
            if not n.strip(): return
            ia_mas_usadas.append({"nombre": n, "url": u, "desc": d})
            self._llenar_ia_usadas()
            self._cargar_lista([x["nombre"] for x in ia_mas_usadas])
            self._guardar()
        elif self.vista_actual == "linea_tiempo":
            vals = self._dialogo_editar("Nuevo hito", [("Año", "", 1), ("Título", "", 1), ("Descripción", "", 4)])
            if not vals: return
            a, t, d = vals
            if not a.strip(): return
            linea_tiempo.append((a, t, d))
            self._llenar_linea_tiempo()
            self._cargar_lista([x for x, _, _ in linea_tiempo])
            self._guardar()
        elif self.vista_actual == "etica":
            vals = self._dialogo_editar("Nueva sección del ensayo", [("Tipo (intro,h1,sub,bul,area,def)", "h1", 1), ("Título", "", 1), ("Contenido", "", 8)])
            if not vals: return
            tp, t, d = vals
            if not tp.strip(): return
            contenido_etica.append((tp.strip(), t, d))
            self._llenar_etica(); self._vista_etica()
            self._guardar()
        elif self.vista_actual == "busqueda":
            vals = self._dialogo_editar("Nueva sección de Algoritmos de Búsqueda", [("Tipo (intro,h1,sub,bul,area,def)", "h1", 1), ("Título", "", 1), ("Contenido", "", 8)])
            if not vals: return
            tp, t, d = vals
            if not tp.strip(): return
            contenido_busqueda.append((tp.strip(), t, d))
            self._llenar_busqueda(); self._vista_busqueda()
            self._guardar()
        else:
            messagebox.showinfo("Info", "En esta vista usa 'Editar' para modificar el contenido.")

    # ---------- ELIMINAR ----------
    def _eliminar_actual(self):
        sel = self.lista.curselection()
        if not sel: return
        item = self._items_actuales[sel[0]]
        if not messagebox.askyesno("Confirmar", f"¿Eliminar '{item}'?"): return
        if self.vista_actual == "glosario":
            if item in glosario: del glosario[item]
            if item in terminos: terminos.remove(item)
            self._cargar_lista(terminos)
        elif self.vista_actual == "clasificacion":
            if item in clasificacion: del clasificacion[item]
            self._vista_clasificacion()
        elif self.vista_actual == "ia_usadas":
            ia_mas_usadas[:] = [x for x in ia_mas_usadas if x["nombre"] != item]
            self._llenar_ia_usadas()
            self._cargar_lista([x["nombre"] for x in ia_mas_usadas])
        elif self.vista_actual == "linea_tiempo":
            idx = sel[0]
            if 0 <= idx < len(linea_tiempo): del linea_tiempo[idx]
            self._llenar_linea_tiempo()
            self._cargar_lista([a for a, _, _ in linea_tiempo])
        else:
            messagebox.showinfo("Info", "En esta vista no se pueden eliminar elementos.")
            return
        self._guardar()

    # ---------- RESTAURAR ----------
    def _restaurar_todo(self):
        if not messagebox.askyesno("Restaurar", "Esto borrará TODOS los cambios guardados y volverá a los datos originales.\n\n¿Continuar?"): return
        try:
            ruta = _ruta_datos()
            if os.path.isfile(ruta): os.remove(ruta)
            messagebox.showinfo("Restaurado", "Datos restaurados a los valores originales.\n\nCierra y vuelve a abrir el programa.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo restaurar:\n{e}")

    # ---------- LLENAR VISTAS ----------
    def _llenar_ia_usadas(self):
        self.txt_ia.config(state="normal")
        self.txt_ia.delete("1.0", tk.END)
        for i, item in enumerate(ia_mas_usadas, start=1):
            self.txt_ia.insert(tk.END, f"{i:>2}.  ", "nombre")
            self.txt_ia.insert(tk.END, item["nombre"], ("nombre", "url"))
            self.txt_ia.insert(tk.END, "\n")
            self.txt_ia.insert(tk.END, "      Enlace: ", "desc")
            self.txt_ia.insert(tk.END, item["url"], ("url",))
            self.txt_ia.insert(tk.END, "\n")
            self.txt_ia.insert(tk.END, f"      {item['desc']}\n", "desc")
            self.txt_ia.insert(tk.END, "-" * 80 + "\n", "sep")
        self.txt_ia.config(state="disabled")

    def _abrir_enlace(self, event):
        index = self.txt_ia.index(f"@{event.x},{event.y}")
        tags = self.txt_ia.tag_names(index)
        if "url" not in tags: return
        lin_i = self.txt_ia.index(f"{index} linestart")
        lin_f = self.txt_ia.index(f"{index} lineend")
        texto = self.txt_ia.get(lin_i, lin_f).strip()
        for item in ia_mas_usadas:
            if item["url"] in texto or item["nombre"] in texto:
                webbrowser.open(item["url"])
                return

    def _llenar_inteligencia(self):
        self.txt_int.config(state="normal")
        self.txt_int.delete("1.0", tk.END)
        for tipo, titulo, contenido in contenido_inteligencia:
            if tipo == "intro": self.txt_int.insert(tk.END, contenido + "\n", "intro")
            elif tipo == "h1": self.txt_int.insert(tk.END, "▌ " + titulo + "\n", "h1")
            elif tipo == "sub": self.txt_int.insert(tk.END, contenido + "\n", "sub")
            elif tipo == "bul": self.txt_int.insert(tk.END, "   •  " + contenido + "\n", "bul")
            elif tipo == "area":
                self.txt_int.insert(tk.END, "  ▸  " + titulo + "\n", "area")
                self.txt_int.insert(tk.END, "      " + contenido + "\n\n", "areatxt")
            elif tipo == "def": self.txt_int.insert(tk.END, "  ★  " + contenido + "\n", "def")
        self.txt_int.config(state="disabled")

    def _llenar_etica(self):
        self.txt_etica.config(state="normal")
        self.txt_etica.delete("1.0", tk.END)
        for tipo, titulo, contenido in contenido_etica:
            if tipo == "intro": self.txt_etica.insert(tk.END, contenido + "\n", "intro")
            elif tipo == "h1": self.txt_etica.insert(tk.END, "▌ " + titulo + "\n", "h1")
            elif tipo == "sub": self.txt_etica.insert(tk.END, contenido + "\n", "sub")
            elif tipo == "bul": self.txt_etica.insert(tk.END, "   •  " + contenido + "\n", "bul")
            elif tipo == "area":
                self.txt_etica.insert(tk.END, "  ▸  " + titulo + "\n", "area")
                self.txt_etica.insert(tk.END, "      " + contenido + "\n\n", "areatxt")
            elif tipo == "def": self.txt_etica.insert(tk.END, "  ★  " + contenido + "\n", "def")
        self.txt_etica.config(state="disabled")

    def _llenar_busqueda(self):
        self.txt_busqueda.config(state="normal")
        self.txt_busqueda.delete("1.0", tk.END)
        for tipo, titulo, contenido in contenido_busqueda:
            if tipo == "intro": self.txt_busqueda.insert(tk.END, contenido + "\n", "intro")
            elif tipo == "h1": self.txt_busqueda.insert(tk.END, "▌ " + titulo + "\n", "h1")
            elif tipo == "sub": self.txt_busqueda.insert(tk.END, contenido + "\n", "sub")
            elif tipo == "bul": self.txt_busqueda.insert(tk.END, "   •  " + contenido + "\n", "bul")
            elif tipo == "area":
                self.txt_busqueda.insert(tk.END, "  ▸  " + titulo + "\n", "area")
                self.txt_busqueda.insert(tk.END, "      " + contenido + "\n\n", "areatxt")
            elif tipo == "def": self.txt_busqueda.insert(tk.END, "  ★  " + contenido + "\n", "def")
        self.txt_busqueda.config(state="disabled")

    def _llenar_linea_tiempo(self):
        self.txt_tiempo.config(state="normal")
        self.txt_tiempo.delete("1.0", tk.END)
        for i, (anio, titulo, desc) in enumerate(linea_tiempo):
            self.txt_tiempo.insert(tk.END, "  ●  ", "vineta")
            self.txt_tiempo.insert(tk.END, f"{anio}\n", "anio")
            self.txt_tiempo.insert(tk.END, f"     {titulo}\n", "titulo")
            self.txt_tiempo.insert(tk.END, f"     {desc}\n", "desc")
            if i < len(linea_tiempo) - 1: self.txt_tiempo.insert(tk.END, "     │\n", "linea")
        self.txt_tiempo.config(state="disabled")

    def _abrir_prezi(self):
        webbrowser.open(ENLACE_PREZI)

    def _abrir_pdf_infografia(self):
        try:
            webbrowser.open(ENLACE_PDF_INFOGRAFIA)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el enlace:\n{e}")

    # ---------- VISTAS ----------
    def _ocultar_todas(self):
        for m in (self.marco_texto_view, self.marco_imagen_view,
                  self.marco_ia_view, self.marco_int_view,
                  self.marco_tiempo_view, self.marco_etica_view,
                  self.marco_busqueda_view, self.marco_infografia_view,
                  self.marco_esquema_view, self.marco_rostro_view):
            m.pack_forget()

    def _vista_glosario(self):
        self.vista_actual = "glosario"
        self.lbl_titulo.config(text="Glosario de Inteligencia Artificial")
        self._ocultar_todas()
        self.marco_texto_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista(terminos)
        self.lbl_termino.config(text="Selecciona un termino")
        self._escribir_texto("Elige un termino de la lista para ver su definicion.")

    def _vista_clasificacion(self):
        self.vista_actual = "clasificacion"
        self.lbl_titulo.config(text="Clasificacion Clasica de la Inteligencia Artificial")
        self._ocultar_todas()
        self.marco_imagen_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista(list(clasificacion.keys()))
        self._imagen_actual = None
        self.lbl_imagen_grande.config(image="", text="Selecciona una categoria")
        self.lbl_desc_categoria.config(text="")
        self._zoom_reset(redibujar=False)
        if self._items_actuales:
            self.lista.selection_clear(0, tk.END)
            self.lista.selection_set(0)
            self._mostrar_categoria(self._items_actuales[0])

    def _vista_ia_usadas(self):
        self.vista_actual = "ia_usadas"
        self.lbl_titulo.config(text="Inteligencia Artificial  >  Herramientas mas utilizadas")
        self._ocultar_todas()
        self.marco_ia_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista([item["nombre"] for item in ia_mas_usadas])
        self.contador.config(text=f"{len(ia_mas_usadas)} herramientas de IA")

    def _vista_inteligencia(self):
        self.vista_actual = "inteligencia"
        self.lbl_titulo.config(text="¿Qué es Inteligencia?")
        self._ocultar_todas()
        self.marco_int_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        secciones = ["¿Qué es Inteligencia?", "Áreas del conocimiento que dieron origen a la IA", "Inteligencia Artificial"]
        self._cargar_lista(secciones)
        self.contador.config(text=f"{len(secciones)} secciones")

    def _vista_etica(self):
        self.vista_actual = "etica"
        self.lbl_titulo.config(text="Actividad Desarrollo - Subproducto No. 5 Ensayo")
        self._ocultar_todas()
        self.marco_etica_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        secciones = [titulo for tipo, titulo, _ in contenido_etica if tipo == "h1"]
        if not secciones: secciones = ["Ensayo completo"]
        self._cargar_lista(secciones)
        self.contador.config(text=f"{len(secciones)} secciones del ensayo")

    def _vista_busqueda(self):
        self.vista_actual = "busqueda"
        self.lbl_titulo.config(text="Algoritmos de Búsqueda en Inteligencia Artificial")
        self._ocultar_todas()
        self.marco_busqueda_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        secciones = [titulo for tipo, titulo, _ in contenido_busqueda if tipo == "h1"]
        if not secciones: secciones = ["Algoritmos de Búsqueda"]
        self._cargar_lista(secciones)
        self.contador.config(text=f"{len(secciones)} secciones")

    def _vista_linea_tiempo(self):
        self.vista_actual = "linea_tiempo"
        self.lbl_titulo.config(text="Línea de Tiempo de la Inteligencia Artificial")
        self._ocultar_todas()
        self.marco_tiempo_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista([anio for anio, _, _ in linea_tiempo])
        self.contador.config(text=f"{len(linea_tiempo)} hitos históricos")

    def _vista_esquema(self):
        self.vista_actual = "esquema"
        self.lbl_titulo.config(text="Esquema de un Sistema Inteligente")
        self._ocultar_todas()
        self.marco_esquema_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista(["Sistema Inteligente"])
        self.contador.config(text="1 esquema")
        if self.imagen_esquema is None: self.imagen_esquema = self._generar_esquema_sistema()
        self.zoom_esq = 1.0
        self._actualizar_lbl_zoom_esq()
        self.root.update_idletasks()
        self._dibujar_esquema()

    def _vista_rostro(self):
        self.vista_actual = "rostro"
        self.lbl_titulo.config(text="Reconocimiento de Rostro con IA")
        self._ocultar_todas()
        self.marco_rostro_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista(["Flujo de Reconocimiento Facial"])
        self.contador.config(text="1 imagen")
        if self.imagen_rostro is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            ruta_img = os.path.join(base_dir, "imagenes", "reconocimiento_rostro.png")
            if os.path.isfile(ruta_img):
                try: self.imagen_rostro = Image.open(ruta_img).convert("RGBA")
                except Exception as e: print(f"Error cargando imagen de rostro: {e}")
            else:
                print(f"Aviso: No se encontró la imagen en {ruta_img}")
                try:
                    self._generar_imagen_simple(ruta_img, "RECONOCIMIENTO", "Falta imagen", "#1e1e2e", "#f38ba8")
                    self.imagen_rostro = Image.open(ruta_img).convert("RGBA")
                except Exception as e: print(f"Error generando imagen de reemplazo: {e}")
        self.zoom_rostro = 1.0
        self._actualizar_lbl_zoom_rostro()
        self.root.update_idletasks()
        self._dibujar_rostro()

    # ---------- INFOGRAFÍA ----------
    def _vista_infografia(self):
        self.vista_actual = "infografia"
        self.lbl_titulo.config(text="Infografía: Clasificación de Algoritmos de Búsqueda")
        self._ocultar_todas()
        self.marco_infografia_view.pack(fill="both", expand=True)
        self.var_busqueda.set("")
        self._cargar_lista(["Infografía de Algoritmos"])
        self.contador.config(text="1 infografía")
        
        if self.imagen_infografia is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            ruta_img = os.path.join(base_dir, "infografia_busqueda.png")
            if os.path.isfile(ruta_img):
                try:
                    self.imagen_infografia = Image.open(ruta_img).convert("RGBA")
                except Exception as e:
                    print(f"Error cargando infografía: {e}")
            else:
                print(f"Aviso: No se encontró la infografía en {ruta_img}")
                try:
                    ancho, alto = 1200, 800
                    img = Image.new("RGB", (ancho, alto), "#1e1e2e")
                    draw = ImageDraw.Draw(img)
                    draw.rectangle([20, 20, ancho - 20, alto - 20], outline="#f38ba8", width=8)
                    draw.text((300, 350), "FALTA LA IMAGEN", fill="#f38ba8", font=ImageFont.truetype("arialbd.ttf", 80) if os.name == 'nt' else ImageFont.load_default())
                    draw.text((200, 450), "Guarda la infografía como 'infografia_busqueda.png' en la misma carpeta.", fill="#e0e0e0", font=ImageFont.truetype("arial.ttf", 30) if os.name == 'nt' else ImageFont.load_default())
                    self.imagen_infografia = img
                except Exception as e:
                    print(f"Error generando imagen de aviso: {e}")

        self.zoom_infografia = 1.0
        self._actualizar_lbl_zoom_infografia()
        self.root.update_idletasks()
        self._dibujar_infografia()

    def _zoom_infografia_in(self):
        if self.vista_actual != "infografia": return
        self.zoom_infografia = min(self.zoom_infografia + self.zoom_paso, self.zoom_max)
        self._actualizar_lbl_zoom_infografia(); self._dibujar_infografia()

    def _zoom_infografia_out(self):
        if self.vista_actual != "infografia": return
        self.zoom_infografia = max(self.zoom_infografia - self.zoom_paso, self.zoom_min)
        self._actualizar_lbl_zoom_infografia(); self._dibujar_infografia()

    def _zoom_infografia_reset(self):
        self.zoom_infografia = 1.0
        self._actualizar_lbl_zoom_infografia(); self._dibujar_infografia()

    def _actualizar_lbl_zoom_infografia(self):
        try: self.lbl_zoom_infografia.config(text=f"{int(round(self.zoom_infografia * 100))}%")
        except Exception: pass

    def _on_resize_infografia(self, event=None):
        if self.vista_actual == "infografia": self._dibujar_infografia()

    def _dibujar_infografia(self):
        if self.imagen_infografia is None: return
        ancho_lbl = self.lbl_infografia.winfo_width()
        alto_lbl  = self.lbl_infografia.winfo_height()
        if ancho_lbl <= 1: ancho_lbl = 1000
        if alto_lbl  <= 1: alto_lbl  = 650
        disp_w = max(ancho_lbl - 20, 100); disp_h = max(alto_lbl - 20, 100)
        original = self.imagen_infografia
        ratio = min(disp_w / original.width, disp_h / original.height)
        base_w = max(1, int(original.width * ratio))
        base_h = max(1, int(original.height * ratio))
        nuevo_w = max(20, int(base_w * self.zoom_infografia))
        nuevo_h = max(20, int(base_h * self.zoom_infografia))
        img_mostrar = original.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img_mostrar)
        self._foto_infografia = foto
        self.lbl_infografia.config(image=foto, text="")

    # ---------- UTILIDADES ----------
    def _cargar_lista(self, items):
        self.lista.delete(0, tk.END)
        self._items_actuales = items
        for t in items: self.lista.insert(tk.END, "  " + t)
        self.contador.config(text=f"{len(items)} elemento(s)")

    def _filtrar(self):
        texto = self.var_busqueda.get().lower().strip()
        if self.vista_actual == "glosario": base = terminos
        elif self.vista_actual == "clasificacion": base = list(clasificacion.keys())
        elif self.vista_actual == "ia_usadas": base = [item["nombre"] for item in ia_mas_usadas]
        elif self.vista_actual == "inteligencia": base = ["¿Qué es Inteligencia?", "Áreas del conocimiento que dieron origen a la IA", "Inteligencia Artificial"]
        elif self.vista_actual == "etica": base = [titulo for tipo, titulo, _ in contenido_etica if tipo == "h1"]
        elif self.vista_actual == "busqueda": base = [titulo for tipo, titulo, _ in contenido_busqueda if tipo == "h1"]
        elif self.vista_actual == "infografia": base = ["Infografía de Algoritmos"]
        elif self.vista_actual == "esquema": base = ["Sistema Inteligente"]
        elif self.vista_actual == "rostro": base = ["Flujo de Reconocimiento Facial"]
        else: base = [anio for anio, _, _ in linea_tiempo]
        
        if not texto:
            self._cargar_lista(base)
            return
        if self.vista_actual == "glosario":
            coincidencias = [t for t in base if texto in t.lower() or texto in glosario.get(t, "").lower()]
        else:
            coincidencias = [c for c in base if texto in c.lower()]
        self._cargar_lista(coincidencias)

    def _seleccionar(self, event=None):
        sel = self.lista.curselection()
        if not sel: return
        item = self._items_actuales[sel[0]]
        if self.vista_actual == "glosario": self._mostrar_termino(item)
        elif self.vista_actual == "clasificacion": self._mostrar_categoria(item)
        elif self.vista_actual == "ia_usadas":
            for tool in ia_mas_usadas:
                if tool["nombre"] == item:
                    webbrowser.open(tool["url"])
                    break
        elif self.vista_actual == "inteligencia": self._ir_a_seccion(item)
        elif self.vista_actual == "linea_tiempo": self._ir_a_anio(item)
        elif self.vista_actual == "etica": self._ir_a_seccion_etica(item)
        elif self.vista_actual == "busqueda": self._ir_a_seccion_busqueda(item)
        elif self.vista_actual == "infografia": pass
        elif self.vista_actual == "rostro": pass

    def _ir_a_seccion(self, titulo):
        try:
            idx = self.txt_int.search(titulo, "1.0", tk.END)
            if idx:
                self.txt_int.see(idx)
                fin = f"{idx}+{len(titulo)}c"
                self.txt_int.tag_add("sel", idx, fin)
                self.txt_int.tag_config("sel", background="#89b4fa", foreground="#1e1e2e")
                self.txt_int.after(800, lambda: self.txt_int.tag_remove("sel", "1.0", tk.END))
        except Exception: pass

    def _ir_a_seccion_etica(self, titulo):
        try:
            idx = self.txt_etica.search(titulo, "1.0", tk.END)
            if idx:
                self.txt_etica.see(idx)
                fin = f"{idx}+{len(titulo)}c"
                self.txt_etica.tag_add("sel", idx, fin)
                self.txt_etica.tag_config("sel", background="#89b4fa", foreground="#1e1e2e")
                self.txt_etica.after(800, lambda: self.txt_etica.tag_remove("sel", "1.0", tk.END))
        except Exception: pass

    def _ir_a_seccion_busqueda(self, titulo):
        try:
            idx = self.txt_busqueda.search(titulo, "1.0", tk.END)
            if idx:
                self.txt_busqueda.see(idx)
                fin = f"{idx}+{len(titulo)}c"
                self.txt_busqueda.tag_add("sel", idx, fin)
                self.txt_busqueda.tag_config("sel", background="#89b4fa", foreground="#1e1e2e")
                self.txt_busqueda.after(800, lambda: self.txt_busqueda.tag_remove("sel", "1.0", tk.END))
        except Exception: pass

    def _ir_a_anio(self, anio):
        try:
            idx = self.txt_tiempo.search(anio, "1.0", tk.END)
            if idx:
                self.txt_tiempo.see(idx)
                fin = f"{idx}+{len(anio)}c"
                self.txt_tiempo.tag_add("sel", idx, fin)
                self.txt_tiempo.tag_config("sel", background="#f9e2af", foreground="#1e1e2e")
                self.txt_tiempo.after(800, lambda: self.txt_tiempo.tag_remove("sel", "1.0", tk.END))
        except Exception: pass

    def _escribir_texto(self, contenido):
        self.txt_definicion.config(state="normal")
        self.txt_definicion.delete("1.0", tk.END)
        self.txt_definicion.insert("1.0", contenido)
        self.txt_definicion.config(state="disabled")

    def _mostrar_termino(self, termino):
        self.lbl_termino.config(text=termino)
        self._escribir_texto(glosario.get(termino, ""))
        self._sincronizar_seleccion(termino)
        if termino == "Esquema Gráfico de Sistema Inteligente":
            self._insertar_imagen_esquema_en_texto()

    def _insertar_imagen_esquema_en_texto(self):
        if self._img_esquema_grafico is None: self._img_esquema_grafico = self._generar_esquema_grafico()
        self.root.update_idletasks()
        ancho_disp = max(self.txt_definicion.winfo_width() - 60, 400)
        original = self._img_esquema_grafico
        ratio = ancho_disp / original.width
        nuevo_w = int(original.width * ratio)
        nuevo_h = int(original.height * ratio)
        img_mostrar = original.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img_mostrar)
        self._fotos_esquema_glosario.append(foto)
        self.txt_definicion.config(state="normal")
        self.txt_definicion.insert(tk.END, "\n\n")
        self.txt_definicion.image_create(tk.END, image=foto, padx=10, pady=10)
        self.txt_definicion.insert(tk.END, "\n")
        self.txt_definicion.config(state="disabled")

    # ---------- IMAGEN (con zoom) ----------
    def _mostrar_categoria(self, categoria):
        if categoria not in clasificacion: return
        info = clasificacion[categoria]
        self.lbl_titulo.config(text=f"Clasificacion Clasica de la IA  >  {categoria}")
        self._imagen_actual = info.get("imagen")
        self.lbl_desc_categoria.config(text=info.get("descripcion", ""))
        self.zoom = 1.0
        self._actualizar_label_zoom()
        self.root.update_idletasks()
        self._dibujar_imagen()
        self._sincronizar_seleccion(categoria)

    def _actualizar_label_zoom(self):
        self.lbl_zoom.config(text=f"{int(round(self.zoom * 100))}%")

    def _dibujar_imagen(self):
        nombre = self._imagen_actual
        if nombre is None or self.imagenes_originales.get(nombre) is None:
            self.lbl_imagen_grande.config(image="", text="(imagen no disponible)")
            return
        ancho_lbl = self.lbl_imagen_grande.winfo_width()
        alto_lbl  = self.lbl_imagen_grande.winfo_height()
        if ancho_lbl <= 1: ancho_lbl = 1000
        if alto_lbl  <= 1: alto_lbl  = 650
        ancho_disp = max(ancho_lbl - 20, 100)
        alto_disp  = max(alto_lbl - 20, 100)
        original = self.imagenes_originales[nombre]
        ratio = min(ancho_disp / original.width, alto_disp / original.height)
        base_w = max(1, int(original.width * ratio))
        base_h = max(1, int(original.height * ratio))
        nuevo_w = max(20, int(base_w * self.zoom))
        nuevo_h = max(20, int(base_h * self.zoom))
        img_mostrar = original.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img_mostrar)
        self.imagenes[nombre] = foto
        self.lbl_imagen_grande.config(image=foto, text="")

    # ---------- ZOOM CLASIFICACIÓN ----------
    def _zoom_in(self):
        if self.vista_actual != "clasificacion" or not self._imagen_actual: return
        self.zoom = min(self.zoom + self.zoom_paso, self.zoom_max)
        self._actualizar_label_zoom(); self._dibujar_imagen()
    def _zoom_out(self):
        if self.vista_actual != "clasificacion" or not self._imagen_actual: return
        self.zoom = max(self.zoom - self.zoom_paso, self.zoom_min)
        self._actualizar_label_zoom(); self._dibujar_imagen()
    def _zoom_reset(self, redibujar=True):
        self.zoom = 1.0; self._actualizar_label_zoom()
        if redibujar and self.vista_actual == "clasificacion" and self._imagen_actual: self._dibujar_imagen()
    def _zoom_fit(self): self._zoom_reset()
    def _on_wheel(self, event):
        if self.vista_actual != "clasificacion" or not self._imagen_actual: return
        if event.delta > 0: self._zoom_in()
        else: self._zoom_out()
    def _on_wheel_linux(self, event):
        if self.vista_actual != "clasificacion" or not self._imagen_actual: return
        if event.num == 4: self._zoom_in()
        elif event.num == 5: self._zoom_out()
    def _on_drag_start(self, event):
        self._arrastrando = True; self._drag_x = event.x; self._drag_y = event.y
    def _on_drag_move(self, event):
        if not self._arrastrando: return
        dx = event.x - self._drag_x; dy = event.y - self._drag_y
        if abs(dx) > 3 or abs(dy) > 3:
            if dx > 0 and dy > 0:   self.lbl_imagen_grande.config(anchor="nw")
            elif dx < 0 and dy > 0: self.lbl_imagen_grande.config(anchor="ne")
            elif dx > 0 and dy < 0: self.lbl_imagen_grande.config(anchor="sw")
            elif dx < 0 and dy < 0: self.lbl_imagen_grande.config(anchor="se")
    def _on_drag_end(self, event): self._arrastrando = False
    def _on_resize_imagen(self, event=None):
        if self.vista_actual == "clasificacion" and self._imagen_actual: self._dibujar_imagen()

    # ---------- ZOOM ESQUEMA ----------
    def _zoom_esquema_in(self):
        if self.vista_actual != "esquema": return
        self.zoom_esq = min(self.zoom_esq + self.zoom_paso, self.zoom_max)
        self._actualizar_lbl_zoom_esq(); self._dibujar_esquema()
    def _zoom_esquema_out(self):
        if self.vista_actual != "esquema": return
        self.zoom_esq = max(self.zoom_esq - self.zoom_paso, self.zoom_min)
        self._actualizar_lbl_zoom_esq(); self._dibujar_esquema()
    def _zoom_esquema_reset(self):
        self.zoom_esq = 1.0
        self._actualizar_lbl_zoom_esq(); self._dibujar_esquema()
    def _actualizar_lbl_zoom_esq(self):
        try: self.lbl_zoom_esq.config(text=f"{int(round(self.zoom_esq * 100))}%")
        except Exception: pass
    def _on_resize_esquema(self, event=None):
        if self.vista_actual == "esquema": self._dibujar_esquema()
    def _dibujar_esquema(self):
        if self.imagen_esquema is None: return
        ancho_lbl = self.lbl_esquema.winfo_width()
        alto_lbl  = self.lbl_esquema.winfo_height()
        if ancho_lbl <= 1: ancho_lbl = 1000
        if alto_lbl  <= 1: alto_lbl  = 650
        disp_w = max(ancho_lbl - 20, 100); disp_h = max(alto_lbl - 20, 100)
        original = self.imagen_esquema
        ratio = min(disp_w / original.width, disp_h / original.height)
        base_w = max(1, int(original.width * ratio))
        base_h = max(1, int(original.height * ratio))
        nuevo_w = max(20, int(base_w * self.zoom_esq))
        nuevo_h = max(20, int(base_h * self.zoom_esq))
        img_mostrar = original.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img_mostrar)
        self._foto_esquema = foto
        self.lbl_esquema.config(image=foto, text="")

    # ---------- ZOOM ROSTRO ----------
    def _zoom_rostro_in(self):
        if self.vista_actual != "rostro": return
        self.zoom_rostro = min(self.zoom_rostro + self.zoom_paso, self.zoom_max)
        self._actualizar_lbl_zoom_rostro(); self._dibujar_rostro()
    def _zoom_rostro_out(self):
        if self.vista_actual != "rostro": return
        self.zoom_rostro = max(self.zoom_rostro - self.zoom_paso, self.zoom_min)
        self._actualizar_lbl_zoom_rostro(); self._dibujar_rostro()
    def _zoom_rostro_reset(self):
        self.zoom_rostro = 1.0
        self._actualizar_lbl_zoom_rostro(); self._dibujar_rostro()
    def _actualizar_lbl_zoom_rostro(self):
        try: self.lbl_zoom_rostro.config(text=f"{int(round(self.zoom_rostro * 100))}%")
        except Exception: pass
    def _on_resize_rostro(self, event=None):
        if self.vista_actual == "rostro": self._dibujar_rostro()
    def _dibujar_rostro(self):
        if self.imagen_rostro is None: return
        ancho_lbl = self.lbl_rostro.winfo_width()
        alto_lbl  = self.lbl_rostro.winfo_height()
        if ancho_lbl <= 1: ancho_lbl = 1000
        if alto_lbl  <= 1: alto_lbl  = 650
        disp_w = max(ancho_lbl - 20, 100); disp_h = max(alto_lbl - 20, 100)
        original = self.imagen_rostro
        ratio = min(disp_w / original.width, disp_h / original.height)
        base_w = max(1, int(original.width * ratio))
        base_h = max(1, int(original.height * ratio))
        nuevo_w = max(20, int(base_w * self.zoom_rostro))
        nuevo_h = max(20, int(base_h * self.zoom_rostro))
        img_mostrar = original.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        foto = ImageTk.PhotoImage(img_mostrar)
        self._foto_rostro = foto
        self.lbl_rostro.config(image=foto, text="")

    # ---------- NAVEGACIÓN ----------
    def _sincronizar_seleccion(self, item):
        if item in self._items_actuales:
            idx = self._items_actuales.index(item)
            self.lista.selection_clear(0, tk.END)
            self.lista.selection_set(idx)
            self.lista.see(idx)

    def _indice_actual(self):
        sel = self.lista.curselection()
        return sel[0] if sel else 0

    def _anterior(self):
        if not self._items_actuales: return
        idx = (self._indice_actual() - 1) % len(self._items_actuales)
        self.lista.selection_clear(0, tk.END)
        self.lista.selection_set(idx); self._seleccionar()

    def _siguiente(self):
        if not self._items_actuales: return
        idx = (self._indice_actual() + 1) % len(self._items_actuales)
        self.lista.selection_clear(0, tk.END)
        self.lista.selection_set(idx); self._seleccionar()

    def _aleatorio(self):
        if not self._items_actuales: return
        item = random.choice(self._items_actuales)
        self._sincronizar_seleccion(item)
        if self.vista_actual == "glosario":       self._mostrar_termino(item)
        elif self.vista_actual == "clasificacion": self._mostrar_categoria(item)
        elif self.vista_actual == "ia_usadas":
            for tool in ia_mas_usadas:
                if tool["nombre"] == item:
                    webbrowser.open(tool["url"]); break
        elif self.vista_actual == "etica":        self._ir_a_seccion_etica(item)
        elif self.vista_actual == "busqueda":     self._ir_a_seccion_busqueda(item)
        elif self.vista_actual == "infografia":   pass
        elif self.vista_actual == "rostro":       pass


# ---------- 8. EJECUCIÓN ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = GlosarioApp(root)
    root.mainloop()