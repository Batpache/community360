"""
Script generador del documento final consolidado:
PROY_U3_Final_Bacab_William.docx
Cumple con las Normas APA 7.ª edición y los lineamientos del proyecto COMMUNITY 360.
Incluye los 7 apartados oficiales y 11 evidencias visuales estructuradas.
"""
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.italic = True
    run.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_body_p(doc, text, bold_prefix=None, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(space_after)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Arial"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(15, 23, 42)
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet_item(doc, bold_title, description):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_title = p.add_run(bold_title)
    r_title.font.name = "Arial"
    r_title.font.size = Pt(10.5)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 23, 42)
    r_desc = p.add_run(" " + description)
    r_desc.font.name = "Arial"
    r_desc.font.size = Pt(10.5)
    r_desc.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_callout(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, "F0FDF4") # Fondo verde tenue esmeralda
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    
    # Borde izquierdo esmeralda
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="24" w:space="0" w:color="059669"/><w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/></w:tcBorders>')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(2)
    r_title = p.add_run(title + "\n")
    r_title.font.name = "Arial"
    r_title.font.size = Pt(10.5)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(4, 120, 87)
    
    r_text = p.add_run(text)
    r_text.font.name = "Arial"
    r_text.font.size = Pt(10)
    r_text.font.color.rgb = RGBColor(51, 65, 85)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(4)
    p_after.paragraph_format.space_after = Pt(4)

def add_image_box(doc, caption, instruction):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="single" w:sz="6" w:color="CBD5E1"/><w:left w:val="single" w:sz="6" w:color="CBD5E1"/><w:bottom w:val="single" w:sz="6" w:color="CBD5E1"/><w:right w:val="single" w:sz="6" w:color="CBD5E1"/></w:tcBorders>')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r_icon = p.add_run("📷 [ESPACIO PARA CAPTURA DE PANTALLA]\n")
    r_icon.font.name = "Arial"
    r_icon.font.size = Pt(9.5)
    r_icon.font.bold = True
    r_icon.font.color.rgb = RGBColor(71, 85, 105)
    
    r_inst = p.add_run(instruction)
    r_inst.font.name = "Arial"
    r_inst.font.size = Pt(9)
    r_inst.font.italic = True
    r_inst.font.color.rgb = RGBColor(100, 116, 139)
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(3)
    p_cap.paragraph_format.space_after = Pt(10)
    r_cap = p_cap.add_run(caption)
    r_cap.font.name = "Arial"
    r_cap.font.size = Pt(9.5)
    r_cap.font.bold = True
    r_cap.font.color.rgb = RGBColor(51, 65, 85)

def build_document():
    doc = docx.Document()
    
    # Configuración de márgenes APA (1 pulgada = 2.54 cm en todos los lados)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

    # ══════════════════════════════════════════════════════════════════════════
    # 1. PORTADA INSTITUCIONAL (APA 7.ª EDICIÓN)
    # ══════════════════════════════════════════════════════════════════════════
    p_num1 = doc.add_paragraph()
    p_num1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_num1.paragraph_format.space_before = Pt(12)
    p_num1.paragraph_format.space_after = Pt(36)
    r_n = p_num1.add_run("1. Portada Institucional (Normas APA 7.ª edición)")
    r_n.font.name = "Arial"; r_n.font.size = Pt(10); r_n.font.bold = True; r_n.font.color.rgb = RGBColor(100, 116, 139)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.3
    p_title.paragraph_format.space_after = Pt(18)
    r_title = p_title.add_run("COMMUNITY 360:\nArquitectura de Datos en la Nube y Dashboard Analítico en Tiempo Real")
    r_title.font.name = "Arial"
    r_title.font.size = Pt(18)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 23, 42)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(40)
    r_sub = p_sub.add_run("Reporte Técnico Integrador y Evaluación de Escalabilidad (Fases 1, 2 y 3)")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(71, 85, 105)
    
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.line_spacing = 1.3
    p_meta.paragraph_format.space_after = Pt(48)
    
    def add_meta_line(label, val):
        r1 = p_meta.add_run(f"{label}: ")
        r1.font.name = "Arial"; r1.font.size = Pt(11); r1.font.bold = True
        r2 = p_meta.add_run(f"{val}\n")
        r2.font.name = "Arial"; r2.font.size = Pt(11)
        
    add_meta_line("Estudiante", "William Marco Manuel Bacab López")
    add_meta_line("Matrícula / Grupo", "7C - IDGS")
    add_meta_line("Asignatura", "Bases de Datos en la Nube (Unidad III)")
    add_meta_line("Docente Evaluador", "Mtro. Lizandro Israel Reyes Castillo")
    add_meta_line("Institución", "Universidad Tecnológica Metropolitana")
    add_meta_line("División", "División de Tecnologías de la Información y Comunicación")
    add_meta_line("Programa Académico", "Ingeniería en Desarrollo y Gestión de Software")
    add_meta_line("Fecha de Entrega", "27 de noviembre de 2026")
    add_meta_line("Lugar", "Mérida, Yucatán, México")
    
    doc.add_page_break()

    # ══════════════════════════════════════════════════════════════════════════
    # 2. DESCRIPCIÓN GENERAL DEL SISTEMA Y SOLUCIÓN PLANTEADA
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "2. Descripción General del Sistema y Solución Planteada")
    
    add_body_p(doc, 
        "COMMUNITY 360 es una solución tecnológica integral diseñada para centralizar, auditar y analizar en tiempo real el comportamiento de una comunidad virtual y presencial de creadores de arte digital, videojuegos, literatura fantástica y eventos culturales. En su estado inicial, la comunidad operaba de forma dispersa a través de múltiples canales digitales (Discord, Telegram, Facebook, TikTok, Instagram y Twitter/X), lo que generaba fragmentación de la información, incapacidad para calcular indicadores de participación global, falta de alertas tempranas sobre deserción comunitaria y un grave riesgo de incumplimiento normativo al almacenar coordenadas de geolocalización sin consentimiento expreso.",
        bold_prefix="Contexto y Problemática: "
    )
    
    add_body_p(doc,
        "Para solucionar esta problemática, se diseñó e implementó una arquitectura en la nube desacoplada en tres capas principales: una base de datos distribuida de baja latencia con Azure Cosmos DB for NoSQL, una API RESTful asíncrona de alto desempeño desarrollada con FastAPI en Python que integra comunicación bidireccional mediante WebSockets, y un dashboard analítico web tipo Single Page Application (SPA) dividido en cinco apartados funcionales que se actualizan dinámicamente sin necesidad de recargar la página.",
        bold_prefix="Solución Planteada: "
    )

    add_heading_2(doc, "2.1. Módulos Funcionales Integrados")
    add_bullet_item(doc, "Módulo 1: Autenticación y Control de Acceso (Login Seguro):", 
        "Controla el ingreso al sistema mediante credenciales almacenadas en la colección especializada 'cuentas_acceso' de Azure Cosmos DB. Emplea hashing criptográfico con Bcrypt (salt dinámico) para proteger las contraseñas y genera tokens JWT (JSON Web Tokens) con algoritmo HS256 firmados con clave simétrica y vigencia de 8 horas. El módulo permite autenticación indistinta mediante nombre de usuario ('lizandro.reyes') o correo electrónico institucional ('lizandro.reyes@utmetropolitana.edu.mx').")
    
    add_image_box(doc, "Figura 1. Pantalla de inicio de sesión seguro con credenciales del docente evaluador.",
        "Inserte aquí la captura de pantalla de la vista de Login en el navegador (loginScreen) con el usuario lizandro.reyes.")

    add_bullet_item(doc, "Módulo 2: Consulta y Agregación de Métricas Históricas (API REST):", 
        "Provee servicios web REST estructurados en formato JSON para la extracción y agregación de indicadores demográficos, distribución etaria, clasificación de creadores de contenido, afinidad temática y hábitos de interacción de los últimos 30 días, implementando estrategias de agregación balanceada para proteger la cuota de Unidades de Solicitud (RU/s).")
    
    add_bullet_item(doc, "Módulo 3: Transmisión y Sincronización en Vivo (WebSockets):", 
        "Implementa un canal persistente full-duplex bajo el estándar RFC 6455 gestionado por una clase en memoria ('ConnectionManager') en FastAPI. Cuando una nueva interacción es enviada a la API mediante el endpoint POST, el servidor la persiste en Cosmos DB y transmite instantáneamente un broadcast a todos los navegadores conectados, actualizando en caliente el feed de auditoría, las tarjetas de KPI y la tabla dinámica.")

    add_bullet_item(doc, "Módulo 4: Cumplimiento Riguroso de Privacidad y Geolocalización:", 
        "Alineado con el Reglamento General de Protección de Datos (RGPD) y la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP). Para los 171 usuarios del padrón que registraron 'consentimiento_datos = false', se purgaron completamente sus atributos de país, estado, ciudad, coordenadas y zona horaria tanto en la base de datos como en los endpoints REST y en los marcadores del mapa satelital.")

    add_heading_2(doc, "2.2. Resumen Detallado de la API REST Desarrollada")
    add_body_p(doc, 
        "La API de COMMUNITY 360 cuenta exactamente con 19 endpoints REST y 1 canal WebSocket, organizados temáticamente según su función operativa en el sistema. La Tabla 1 sintetiza cada uno de estos servicios web, su verbo HTTP, el propósito técnico y su interacción directa con el dashboard.")

    p_tbl1 = doc.add_paragraph()
    p_tbl1.paragraph_format.space_before = Pt(8)
    p_tbl1.paragraph_format.space_after = Pt(2)
    r_t1 = p_tbl1.add_run("Tabla 1\n")
    r_t1.font.name = "Arial"; r_t1.font.size = Pt(10); r_t1.font.bold = True
    r_t1_sub = p_tbl1.add_run("Inventario y Propósito de los Endpoints de la API REST y WebSockets")
    r_t1_sub.font.name = "Arial"; r_t1_sub.font.size = Pt(10); r_t1_sub.font.italic = True

    # Tabla de Endpoints
    tbl_endpoints = doc.add_table(rows=21, cols=4)
    tbl_endpoints.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Método", "Ruta del Endpoint", "Propósito Funcional", "Interacción con Dashboard"]
    col_widths = [Inches(1.0), Inches(2.2), Inches(3.0), Inches(1.8)]

    # Estilo cabecera
    for i, h in enumerate(headers):
        cell = tbl_endpoints.cell(0, i)
        cell.width = col_widths[i]
        set_cell_background(cell, "065F46") # Verde oscuro
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Arial"; r.font.size = Pt(9.5); r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    endpoints_data = [
        ("POST", "/api/auth/login", "Valida usuario/correo y contraseña con Bcrypt en Cosmos DB y genera JWT", "Pantalla de Login"),
        ("GET", "/api/metricas/resumen", "Retorna KPIs principales (padrón, activos, en riesgo, inactivos, sentimiento)", "Apartado 1 (KPIs)"),
        ("GET", "/api/metricas/rangos-edad", "Calcula distribución etaria cruzada por estado de actividad", "Apartado 2 (Barras)"),
        ("GET", "/api/metricas/artistas", "Proporción cuantitativa de creadores de contenido vs miembros regulares", "Apartado 2 (Dona)"),
        ("GET", "/api/metricas/consentimiento", "Auditoría de cumplimiento de privacidad (897 aprobados vs 171 purgados)", "Apartado 2 (Dona)"),
        ("GET", "/api/metricas/intereses", "Frecuencia de afinidades culturales declaradas al ingresar a la comunidad", "Apartado 2 (Top 10)"),
        ("GET", "/api/metricas/fursona", "Distribución de especies de avatares / fursonas de identidad comunitaria", "Apartado 2 (Barras H)"),
        ("GET", "/api/metricas/plataformas", "Distribución de usuarios por red social principal y estatus de actividad", "Apartado 3 (Barras)"),
        ("GET", "/api/metricas/paises", "Listado de países con miembros auditados bajo consentimiento", "Apartado 3 (Barras)"),
        ("GET", "/api/metricas/mapa-puntos", "Coordenadas geográficas consolidadas por ciudad para renderizado cartográfico", "Apartado 3 (Leaflet)"),
        ("GET", "/api/metricas/geografia", "Concentración de miembros en las entidades federativas de México", "Apartado 3 (Dona/Lista)"),
        ("GET", "/api/metricas/interacciones/tipos", "Desglose por formato de evento (mensajes, comentarios, reacciones, encuestas)", "Apartado 4 (Dona)"),
        ("GET", "/api/metricas/interacciones/dispositivos", "Distribución de plataformas cliente (Android, iOS, Web, Escritorio)", "Apartado 4 (Pastel)"),
        ("GET", "/api/metricas/interacciones/canales", "Procedencia de interacciones por red social de origen", "Apartado 4 (Polar Area)"),
        ("GET", "/api/metricas/interacciones/temas", "Conteo de temas de conversación recurrentes en la comunidad", "Apartado 4 (Barras)"),
        ("GET", "/api/metricas/interacciones/matriz-dias", "Matriz analítica bidimensional cruzando 7 días de la semana vs 5 tipos", "Apartado 4 (Heatmap)"),
        ("GET", "/api/metricas/actividad", "Promedios mensuales de mensajes, reacciones y comisiones (activos vs riesgo)", "Apartado 4 (Barras)"),
        ("GET", "/api/interacciones/recientes", "Retorna últimas interacciones válidas con límite parametrizable", "Consumo general"),
        ("GET", "/api/interacciones/buscar", "Buscador multicriterio por ID de usuario, canal y paginación", "Apartado 5 (Tabla)"),
        ("POST", "/api/interacciones/nueva", "Ingesta de interacciones, validación de esquemas y broadcast WebSocket", "Ingesta en vivo"),
    ]

    for row_idx, data in enumerate(endpoints_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate(data):
            cell = tbl_endpoints.cell(row_idx, col_idx)
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Arial"; r.font.size = Pt(8.5)
            if col_idx == 0:
                r.font.bold = True
                if text == "POST": r.font.color.rgb = RGBColor(5, 150, 105)
                elif text == "GET": r.font.color.rgb = RGBColor(2, 132, 199)
            elif col_idx == 1:
                r.font.name = "Consolas"
                r.font.size = Pt(8)

    p_tbl1_note = doc.add_paragraph()
    p_tbl1_note.paragraph_format.space_before = Pt(3)
    p_tbl1_note.paragraph_format.space_after = Pt(8)
    r_n1 = p_tbl1_note.add_run("Nota. Además de los 19 endpoints REST, el sistema expone la ruta WebSocket /ws para la comunicación full-duplex en tiempo real.")
    r_n1.font.name = "Arial"; r_n1.font.size = Pt(8.5); r_n1.font.italic = True; r_n1.font.color.rgb = RGBColor(100, 116, 139)

    add_image_box(doc, "Figura 2. Documentación interactiva de la API REST generada con Swagger UI / OpenAPI.",
        "Inserte aquí la captura de pantalla de la interfaz /docs mostrando los endpoints REST y el WebSocket /ws.")

    # ══════════════════════════════════════════════════════════════════════════
    # 3. EVOLUCIÓN DEL STACK TECNOLÓGICO
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "3. Evolución del Stack Tecnológico")
    
    add_body_p(doc,
        "A lo largo del desarrollo de las tres fases del proyecto integrador, la arquitectura técnica experimentó mejoras sustanciales para responder a los desafíos de concurrencia, costos de procesamiento en la nube, experiencia interactiva de usuario y rigor normativo. A continuación se presentan las herramientas finales empleadas y la justificación de los cambios efectuados con respecto a la propuesta original de la Fase 1.")

    add_heading_2(doc, "3.1. Listado de Tecnologías Finales Empleadas")
    add_bullet_item(doc, "Base de Datos en la Nube (PaaS):", 
        "Azure Cosmos DB for NoSQL. Base de datos distribuida 'Community360' configurada con 400 RU/s compartidos y 5 colecciones especializadas: 'usuarios' (PartitionKey: /id), 'interacciones' (PartitionKey: /id_usuario), 'cuarentena_interacciones' (PartitionKey: /motivo_rechazo), 'bitacora_carga' (PartitionKey: /archivo) y 'cuentas_acceso' (PartitionKey: /usuario).")
    
    add_image_box(doc, "Figura 3. Explorador de datos en el portal de Azure Cosmos DB con los cinco contenedores aprovisionados.",
        "Inserte aquí la captura de pantalla del portal de Azure Cosmos DB mostrando la base de datos Community360 y sus contenedores.")

    add_bullet_item(doc, "Backend y Servidor de Aplicaciones:", 
        "Python 3.11+, FastAPI (framework asíncrono ASGI), Pydantic v2 (validación estricta de modelos de datos), Bcrypt (hashing criptográfico de credenciales), PyJWT (generación y firma de tokens de sesión), y Uvicorn (servidor web ASGI de alto rendimiento).")

    add_bullet_item(doc, "Frontend y Visualización:", 
        "HTML5 semántico estructurado en Single Page Application (SPA), Tailwind CSS (framework utilitario moderno cargado vía CDN para estilos limpios y responsivos), JavaScript Vanilla ES6+ modular, Chart.js 4.4 (gráficas estadísticas interactivas tipo doughnut, barras apiladas, polar area y pie) y Leaflet.js 1.9 (mapeo satelital interactivo con capas de OpenStreetMap).")

    add_bullet_item(doc, "Comunicación en Tiempo Real:", 
        "Protocolo WebSockets (RFC 6455) nativo en FastAPI con gestor de conexiones 'ConnectionManager' en memoria y reconexión exponencial automática en el cliente frontend.")

    add_bullet_item(doc, "Plataforma de Despliegue e Integración Continua:", 
        "Render Web Services (PaaS en contenedor Linux con puerto dinámico $PORT y certificados SSL/TLS automáticos) enlazado con repositorio GitHub bajo flujo de despliegue continuo (CI/CD).")

    add_heading_2(doc, "3.2. Modificaciones Respecto a la Fase 1 y Justificación Técnica")
    add_body_p(doc,
        "Durante la ejecución del proyecto se tomaron decisiones de ingeniería que optimizaron la arquitectura inicialmente propuesta en la Fase 1:")

    add_bullet_item(doc, "Sustitución de Polling HTTP por WebSockets Nativos:", 
        "En la Fase 1 se había contemplado actualizar el dashboard realizando peticiones HTTP periódicas cada 15 segundos (Short Polling). Este enfoque fue descartado debido a que provocaba un consumo continuo e innecesario de Unidades de Solicitud (RU/s) en Cosmos DB aún sin tráfico nuevo, saturaba el ancho de banda y generaba latencia artificial. La adopción de WebSockets redujo el consumo de RU/s a cero en reposo y permitió reflejar las nuevas interacciones en menos de 100 milisegundos tras su persistencia.")

    add_bullet_item(doc, "Adopción de Leaflet y OpenStreetMap en lugar de Mapas Propietarios:", 
        "Inicialmente se analizó integrar Google Maps Platform. Sin embargo, los requerimientos de facturación obligatoria, tarjetas de crédito y cuotas de consumo por petición representaban un riesgo de suspensión. Se seleccionó Leaflet.js con OpenStreetMap, logrando un mapa global interactivo completamente gratuito, ligero y con marcadores circulares dinámicos escalados según el volumen de usuarios auditados.")

    add_bullet_item(doc, "Creación Formal de la Colección 'cuarentena_interacciones':", 
        "En la Fase 1 se asumió que los archivos CSV contarían con integridad referencial completa. Al ejecutar la auditoría ETL en la Fase 2, se descubrió que 793 de las 1000 interacciones eran huérfanas (apuntaban a identificadores de usuario no existentes en el padrón). En lugar de eliminar estos registros perdiendo evidencia o forzar su inserción corrompiendo la base de datos, se creó la colección de cuarentena con clave de partición '/motivo_rechazo', garantizando trazabilidad y cumplimiento de auditoría.")

    add_bullet_item(doc, "Refactorización del Dashboard en 5 Apartados Modulares con Tabs:", 
        "La propuesta inicial de la Fase 1 contemplaba una vista única en cascada vertical. Al incorporar las 12 visualizaciones analíticas, la matriz de calor y el mapa interactivo, la página resultaba abrumadora y propensa a fallas de renderizado de canvas. Se rediseñó en una barra de pestañas fija con 5 apartados temáticos y persistencia de hash en la URL (#resumen, #demografia, #geografia, #actividad, #explorador), incluyendo auto-ajuste de tamaño ('invalidateSize') para Leaflet.")

    # ══════════════════════════════════════════════════════════════════════════
    # 4. ANÁLISIS DE BASE DE DATOS Y ESCALABILIDAD (ENFOQUE PRINCIPAL)
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "4. Análisis de Base de Datos y Escalabilidad (Enfoque Principal)")
    
    add_body_p(doc,
        "Un componente central de la evaluación técnica de este miniproyecto consiste en analizar cómo responde la arquitectura de persistencia implementada ante escenarios de crecimiento exponencial y qué transformaciones de diseño son necesarias para sostener una carga de nivel empresarial.",
        bold_prefix="Premisa de Evaluación: "
    )

    add_heading_2(doc, "4.1. Evaluación de Soporte ante Grandes Volúmenes de Información")
    add_body_p(doc,
        "Actualmente, COMMUNITY 360 opera con un padrón depurado de 1068 usuarios y 207 interacciones válidas procesadas sobre una provisión de 400 RU/s compartidos en Azure Cosmos DB for NoSQL. Si la plataforma experimentara un crecimiento masivo, pasando de mil registros a cientos de miles o millones de interacciones activas en tiempo real, la arquitectura actual enfrentaría tres cuellos de botella críticos:")

    add_bullet_item(doc, "Cuello de Botella 1: Saturación de Throughput (Respuestas HTTP 429):", 
        "Con una capacidad de 400 RU/s compartida entre cinco colecciones, cada contenedor dispone de un promedio efectivo menor a 80 RU/s. Una inserción individual consume entre 5 y 12 RU/s; por ende, un tráfico concurrente de más de 30 escrituras por segundo agotaría la cuota instantánea, provocando excepciones de tipo 'RequestRateTooLargeException' (HTTP 429) y rechazando transacciones.")

    add_bullet_item(doc, "Cuello de Botella 2: Consultas Analíticas Cross-Partition:", 
        "Endpoints como '/api/metricas/resumen' ejecutan agregaciones ('COUNT(1)', 'AVG(c.sentimiento)') que recorren todas las particiones físicas de la base de datos. En un escenario con 500,000 registros repartidos en decenas de particiones físicas, cada ejecución de estas consultas consumiría cientos de RU/s y elevaría la latencia de respuesta de 40 milisegundos a más de 3 segundos, degradando severamente el dashboard.")

    add_bullet_item(doc, "Cuello de Botella 3: Límite de Partición Lógica de 20 GB:", 
        "La colección 'interacciones' utiliza '/id_usuario' como clave de partición. Azure Cosmos DB impone un límite estricto de 20 GB de almacenamiento por partición lógica. Miembros altamente activos (como bots comunitarios o creadores verificados) que acumulen millones de mensajes a lo largo del tiempo alcanzarían dicho límite físico, bloqueando permanentemente nuevas inserciones para esos usuarios.")

    add_heading_2(doc, "4.2. Modificaciones Propuestas para Escalar a Nivel Empresarial")
    add_body_p(doc,
        "Para transformar COMMUNITY 360 en una solución de alta concurrencia capaz de soportar millones de interacciones diarias con disponibilidad de 99.999%, se proponen cinco modificaciones arquitectónicas fundamentadas:")

    add_bullet_item(doc, "1. Capa de Caché en Memoria (Arquitectura Híbrida con Redis):", 
        "Implementar Azure Cache for Redis como capa intermedia entre FastAPI y Cosmos DB. Los endpoints de métricas analíticas (KPIs, demografía, países) consultarán primero la memoria RAM con un Time-To-Live (TTL) de 60 segundos. Esto absorbería más del 92% de las peticiones de lectura sin tocar la base de datos, reduciendo el consumo de RU/s y entregando tiempos de respuesta submilimétricos (< 5 ms).")

    add_bullet_item(doc, "2. Procesamiento Orientado a Eventos con Change Feed y Azure Functions:", 
        "Eliminar las consultas analíticas pesadas en tiempo de ejecución. Al habilitar el 'Change Feed' de Cosmos DB, cada nueva interacción insertada activará una Azure Function sin servidor (Serverless) que actualizará incrementalmente un único documento consolidado ('resumen_metricas_global'). El dashboard leerá este documento mediante una 'point-read' directa por ID, consumiendo exactamente 1 sola RU sin importar el tamaño del padrón.")

    add_bullet_item(doc, "3. Configuración de Throughput con Autoscale Dinámico:", 
        "Migrar la provisión fija de 400 RU/s a un esquema 'Cosmos DB Autoscale' con un rango de 400 a 4,000 RU/s. El sistema escalará automáticamente su potencia de procesamiento en picos de alta actividad (convenciones, transmisiones en vivo o votaciones) y descenderá al piso básico en horarios nocturnos, optimizando el costo operativo.")

    add_bullet_item(doc, "4. Desacoplamiento de Ingesta Masiva con Apache Kafka o Azure Event Hubs:", 
        "Interponer un broker de mensajería para desacoplar la recepción de mensajes desde redes sociales (Discord, Telegram bots). Las peticiones entrantes se encolan en milisegundos en Event Hubs, y un servicio consumidor escribe en lotes optimizados ('Bulk Upsert') en Cosmos DB, evitando que ráfagas repentinas saturen la base de datos.")

    add_bullet_item(doc, "5. Clave de Partición Sintética Compuesta para Interacciones:", 
        "Modificar la PartitionKey de la colección 'interacciones' de '/id_usuario' a una clave sintética compuesta '/id_usuario_mes' (ejemplo: 'U000852_2026-11'). Con esto, las interacciones de un mismo usuario se dividen naturalmente mes a mes en diferentes particiones lógicas, erradicando el riesgo de alcanzar el límite físico de 20 GB.")

    # ══════════════════════════════════════════════════════════════════════════
    # 5. EVIDENCIAS DEL SISTEMA DESPLEGADO
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "5. Evidencias del Sistema Desplegado")
    
    add_heading_2(doc, "5.1. Arquitectura de Consumo: WebSockets vs. Peticiones REST")
    add_body_p(doc,
        "El diseño del dashboard balancea cuidadosamente el uso de peticiones REST y canales WebSockets según la volatilidad de los datos y su impacto en el rendimiento. La Tabla 2 expone los criterios técnicos adoptados para cada apartado del sistema.")

    p_tbl2 = doc.add_paragraph()
    p_tbl2.paragraph_format.space_before = Pt(6)
    p_tbl2.paragraph_format.space_after = Pt(2)
    r_t2 = p_tbl2.add_run("Tabla 2\n")
    r_t2.font.name = "Arial"; r_t2.font.size = Pt(10); r_t2.font.bold = True
    r_t2_sub = p_tbl2.add_run("Distribución de la Arquitectura de Consumo de Datos en el Dashboard")
    r_t2_sub.font.name = "Arial"; r_t2_sub.font.size = Pt(10); r_t2_sub.font.italic = True

    tbl_consumo = doc.add_table(rows=6, cols=4)
    tbl_consumo.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_headers = ["Sección / Apartado", "Mecanismo", "Frecuencia de Actualización", "Justificación Técnica"]
    c_widths = [Inches(1.8), Inches(1.2), Inches(1.8), Inches(2.6)]

    for i, h in enumerate(c_headers):
        cell = tbl_consumo.cell(0, i)
        cell.width = c_widths[i]
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Arial"; r.font.size = Pt(9.5); r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    consumo_data = [
        ("Apartado 1: Resumen y Feed", "Híbrido (REST + WS)", "REST al cargar; WS instantáneo en evento", "Carga inicial consolidada de KPIs por REST; actualización inmediata de contadores y feed vía WebSockets ante cada inserción."),
        ("Apartado 2: Demografía", "REST bajo demanda", "Al ingresar a la pestaña o F5", "Datos históricos estables que no varían segundo a segundo. Cargarlos por REST evita saturar los paquetes de sockets."),
        ("Apartado 3: Geografía y Mapa", "REST bajo demanda", "Al ingresar a la pestaña", "El renderizado de Leaflet y capas GeoJSON requiere payload estructurado. El evento resize() se dispara al abrir el tab."),
        ("Apartado 4: Actividad y Matriz", "REST con refresco WS", "REST inicial; refresco automático en evento", "La matriz de calor 7x5 recalcula marginales en memoria. Cuando llega un evento por WebSocket, el heatmap se refresca."),
        ("Apartado 5: Explorador", "Híbrido (REST + WS)", "Paginación y filtro REST; filas en vivo por WS", "Las consultas complejas con filtro por usuario y canal viajan por REST; las nuevas interacciones se agregan en vivo."),
    ]

    for row_idx, data in enumerate(consumo_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate(data):
            cell = tbl_consumo.cell(row_idx, col_idx)
            cell.width = c_widths[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Arial"; r.font.size = Pt(8.5)
            if col_idx == 0: r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2(doc, "5.2. Justificación y Evidencias Visuales de los 5 Apartados del Dashboard")
    add_body_p(doc,
        "A continuación se presenta la evidencia gráfica y la justificación estratégica de cada uno de los cinco apartados que conforman el dashboard desplegado:")

    add_bullet_item(doc, "Apartado 1: Resumen Ejecutivo y Salud del Padrón:", 
        "Monitorea el tamaño total de la comunidad (1068 miembros), su proporción de actividad (43.2% activos, 31.5% en riesgo y 25.3% inactivos) y el feed de auditoría en vivo.")
    add_image_box(doc, "Figura 4. Apartado 1: Resumen Ejecutivo, tarjetas de KPIs y feed de sincronización en tiempo real.",
        "Inserte aquí la captura de pantalla del Apartado 1 del dashboard mostrando los KPIs, la barra de proporción y el feed WebSocket.")

    add_bullet_item(doc, "Apartado 2: Demografía, Privacidad e Identidad Cultural:", 
        "Presenta la concentración etaria (pico entre 22 y 30 años), creadores de contenido (28.4% artistas), regla de consentimiento y ranking de intereses (arte digital, videojuegos, anime).")
    add_image_box(doc, "Figura 5. Apartado 2: Demografía, regla de consentimiento (RGPD) e intereses culturales.",
        "Inserte aquí la captura de pantalla del Apartado 2 con las gráficas de edad, dona de artistas, consentimiento y especies de fursona.")

    add_bullet_item(doc, "Apartado 3: Presencia Geográfica y Canales de Vinculación:", 
        "Muestra el mapa satelital interactivo mundial con Leaflet OSM (897 miembros autorizados escalados por radio) y la concentración por estados (Yucatán, CDMX, Jalisco y Nuevo León).")
    add_image_box(doc, "Figura 6. Apartado 3: Presencia geográfica global y mapa satelital interactivo con Leaflet OpenStreetMap.",
        "Inserte aquí la captura de pantalla del Apartado 3 con el mapa global interactivo y el desglose detallado de estados.")

    add_bullet_item(doc, "Apartado 4: Comportamiento, Frecuencia y Hábitos:", 
        "Contiene el mapa de calor bidimensional 7x5 (evidenciando picos de fin de semana), hábitos de consumo cultural y desglose cromático por tipo de evento y dispositivo.")
    add_image_box(doc, "Figura 7. Apartado 4: Matriz de calor (Heatmap 7x5) y desglose técnico de interacciones.",
        "Inserte aquí la captura de pantalla del Apartado 4 con la matriz de días vs tipos y las gráficas de actividad promedio.")

    add_bullet_item(doc, "Apartado 5: Explorador y Auditoría de Interacciones:", 
        "Provee una consola de búsqueda granular por ID de usuario y canal, con tabla dinámica que recibe eventos en vivo sin refrescar el navegador.")
    add_image_box(doc, "Figura 8. Apartado 5: Explorador y auditoría granular de interacciones con filtrado multicriterio.",
        "Inserte aquí la captura de pantalla del Apartado 5 con la tabla de datos y los filtros por usuario y canal.")

    add_heading_2(doc, "5.3. Pruebas Funcionales de Actualización en Vivo (Protocolo con Postman)")
    add_body_p(doc,
        "Para evidenciar el correcto funcionamiento del pipeline de datos en tiempo real, se ejecutaron tres pruebas funcionales en captura de pantalla dividida (petición POST en Postman/Swagger a la izquierda y el Dashboard en el navegador a la derecha), demostrando la recepción reactiva instantánea sin recargar la página.")

    add_callout(doc, "Prueba 1: Ingesta de Mensaje Positivo en Discord",
        "Ruta POST: /api/interacciones/nueva\n"
        "Payload JSON: {\"id_usuario\": \"U000004\", \"canal\": \"Discord\", \"tipo\": \"mensaje\", \"texto\": \"Excelente sesión de diseño digital en vivo, muchas gracias por el tip\", \"tema\": \"arte_digital\", \"sentimiento\": 0.88, \"dispositivo\": \"Escritorio\", \"etiquetas\": [\"arte\", \"taller\"]}\n"
        "Comportamiento: El WebSocket recibe el evento instantáneamente, el Feed del Apartado 1 añade una tarjeta verde esmeralda con el icono ⚡, el contador general de interacciones aumenta y la tabla del Apartado 5 agrega la fila en tiempo real.")
    
    add_image_box(doc, "Figura 9. Prueba 1 en Vivo: Petición POST en Postman y actualización reactiva en el dashboard.",
        "Inserte aquí la captura de pantalla dividida: Postman enviando el mensaje a la izquierda y el Dashboard actualizando feed y tabla a la derecha.")

    add_callout(doc, "Prueba 2: Registro de Comentario Crítico en Facebook",
        "Ruta POST: /api/interacciones/nueva\n"
        "Payload JSON: {\"id_usuario\": \"U000018\", \"canal\": \"Facebook\", \"tipo\": \"comentario\", \"texto\": \"El servidor de videojuegos estuvo presentando caídas durante toda la tarde\", \"tema\": \"videojuegos\", \"sentimiento\": -0.65, \"dispositivo\": \"Android\", \"etiquetas\": [\"servidor\", \"reporte\"]}\n"
        "Comportamiento: La interacción es catalogada con badge de sentimiento negativo en rojo (-0.65), la aguja del indicador de sentimiento global se desplaza hacia la izquierda en tiempo real y el evento se almacena en Cosmos DB.")

    add_image_box(doc, "Figura 10. Prueba 2 en Vivo: Inserción de comentario crítico y variación del indicador de sentimiento.",
        "Inserte aquí la captura de pantalla dividida: Postman enviando comentario negativo a la izquierda y el indicador de sentimiento variando en el dashboard.")

    add_callout(doc, "Prueba 3: Confirmación de Asistencia a Evento (RSVP)",
        "Ruta POST: /api/interacciones/nueva\n"
        "Payload JSON: {\"id_usuario\": \"U000023\", \"canal\": \"Telegram\", \"tipo\": \"rsvp_evento\", \"texto\": \"Asistencia confirmada para la convención cultural del sábado\", \"tema\": \"convencion\", \"sentimiento\": 0.95, \"dispositivo\": \"iOS\", \"etiquetas\": [\"convencion\", \"rsvp\"]}\n"
        "Comportamiento: El tipo de evento es reconocido con badge de color fucsia distintivo ('rsvp_evento'), se notifica por WebSocket y la matriz de calor del Apartado 4 refresca su recuento en la columna correspondiente al día de la semana.")

    add_image_box(doc, "Figura 11. Prueba 3 en Vivo: Registro de RSVP a evento y refresco dinámico de la matriz analítica.",
        "Inserte aquí la captura de pantalla dividida: Postman enviando RSVP a la izquierda y la matriz de calor refrescándose a la derecha.")

    # ══════════════════════════════════════════════════════════════════════════
    # 6. ENLACES DE DESPLIEGUE Y CREDENCIALES DE EVALUACIÓN
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "6. Enlaces de Despliegue y Credenciales de Evaluación (Obligatorio)")
    
    add_body_p(doc,
        "El sistema se encuentra 100% desplegado y operativo en la infraestructura cloud de Render con conexión directa a la base de datos en producción de Azure Cosmos DB. Los accesos requeridos por los lineamientos institucionales se especifican en la Tabla 3.")

    p_tbl3 = doc.add_paragraph()
    p_tbl3.paragraph_format.space_before = Pt(6)
    p_tbl3.paragraph_format.space_after = Pt(2)
    r_t3 = p_tbl3.add_run("Tabla 3\n")
    r_t3.font.name = "Arial"; r_t3.font.size = Pt(10); r_t3.font.bold = True
    r_t3_sub = p_tbl3.add_run("Credenciales Oficiales de Evaluación y Enlaces de Despliegue en la Nube")
    r_t3_sub.font.name = "Arial"; r_t3_sub.font.size = Pt(10); r_t3_sub.font.italic = True

    tbl_creds = doc.add_table(rows=6, cols=3)
    tbl_creds.alignment = WD_TABLE_ALIGNMENT.CENTER
    cr_headers = ["Parámetro de Evaluación", "Dato / Valor de Acceso", "Descripción y Validación"]
    cr_widths = [Inches(2.2), Inches(2.6), Inches(2.6)]

    for i, h in enumerate(cr_headers):
        cell = tbl_creds.cell(0, i)
        cell.width = cr_widths[i]
        set_cell_background(cell, "065F46")
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Arial"; r.font.size = Pt(9.5); r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    creds_data = [
        ("URL Pública del Proyecto (Render)", "https://community360-uxnx.onrender.com", "Aplicación web completa (Frontend SPA + Backend FastAPI + WebSockets) activa en línea."),
        ("Documentación Interactiva (Swagger)", "https://community360-uxnx.onrender.com/docs", "Consola OpenAPI interactiva para probar los 19 endpoints REST y el esquema de modelos."),
        ("Repositorio Oficial (GitHub)", "https://github.com/Batpache/community360", "Código fuente versionado con historial de commits de las Fases 1, 2 y 3."),
        ("Usuario Docente Autorizado", "lizandro.reyes", "Cuenta oficial creada en Cosmos DB ('cuentas_acceso') con rol 'admin'."),
        ("Correo Docente Autorizado", "lizandro.reyes@utmetropolitana.edu.mx", "Permite inicio de sesión alternativo ingresando el correo institucional."),
    ]

    for row_idx, data in enumerate(creds_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate(data):
            cell = tbl_creds.cell(row_idx, col_idx)
            cell.width = cr_widths[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.05
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Arial"; r.font.size = Pt(8.5)
            if col_idx == 0: r.font.bold = True
            elif col_idx == 1: 
                r.font.name = "Consolas"
                r.font.size = Pt(8)
                r.font.color.rgb = RGBColor(5, 150, 105)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_callout(doc, "Credenciales de Acceso Docente Obligatorias",
        "• Usuario: lizandro.reyes\n"
        "• Correo Institucional: lizandro.reyes@utmetropolitana.edu.mx\n"
        "• Contraseña Oficial: lizandr0_reye$\n"
        "• Estado de la cuenta: Activa y verificada en la colección 'cuentas_acceso' de Azure Cosmos DB con permisos de Administrador.")

    # ══════════════════════════════════════════════════════════════════════════
    # 7. CONCLUSIONES Y REFERENCIAS BIBLIOGRÁFICAS (APA 7)
    # ══════════════════════════════════════════════════════════════════════════
    add_heading_1(doc, "7. Conclusiones y Referencias Bibliográficas")
    
    add_heading_2(doc, "7.1. Reflexión Personal y Aprendizajes del Proyecto")
    add_body_p(doc,
        "El desarrollo del proyecto COMMUNITY 360 a lo largo de las tres fases representó una experiencia de ingeniería sumamente formativa, permitiendo articular conceptos teóricos de bases de datos no relacionales, diseño de arquitecturas en la nube, procesamiento de datos y desarrollo web asíncrono en una solución funcional de impacto real.",
        bold_prefix="Integración de Conocimientos: "
    )

    add_body_p(doc,
        "En la Fase 1 comprendí que diseñar para NoSQL exige un cambio de paradigma radical: en lugar de normalizar buscando evitar redundancia a toda costa, el modelado en Azure Cosmos DB debe centrarse en los patrones de acceso de las consultas, la elección estratégica de la PartitionKey para balancear el consumo de RU/s y la decisión consciente entre incrustar datos altamente cohesivos o referenciar colecciones de crecimiento ilimitado. En la Fase 2, la auditoría ETL evidenció la cruda realidad de los datos en el mundo real, donde la presencia de 793 registros huérfanos y 171 usuarios sin consentimiento exigió implementar mecanismos rigurosos de cuarentena y depuración estricta para garantizar la integridad y el apego a la ley.",
        bold_prefix="De la Teoría al Mundo Real: "
    )

    add_body_p(doc,
        "Finalmente, en la Fase 3, lograr que FastAPI consumiera datos desde Azure Cosmos DB y los transmitiera instantáneamente a un dashboard moderno con WebSockets me demostró el valor de las arquitecturas reactivas. Enfrentar las limitaciones del tier gratuito de la nube (como los 400 RU/s y las respuestas HTTP 429) me brindó una visión profunda sobre la importancia de desacoplar servicios con colas de mensajería (Kafka/Event Hubs) y capas de caché en memoria (Redis) para construir software escalable, resiliente y preparado para el entorno productivo.",
        bold_prefix="Consolidación Profesional: "
    )

    add_heading_2(doc, "7.2. Referencias Bibliográficas (Normas APA 7.ª Edición)")

    refs = [
        "American Psychological Association. (2020). Publication manual of the American Psychological Association (7.ª ed.). https://doi.org/10.1037/0000165-000",
        "FastAPI. (2026). WebSockets and real-time bidirectional communication. Tiangolo Software. https://fastapi.tiangolo.com/advanced/websockets/",
        "Fette, I., & Melnikov, A. (2011). The WebSocket Protocol (RFC 6455). Internet Engineering Task Force (IETF). https://doi.org/10.17487/RFC6455",
        "Microsoft. (2026a). Azure Cosmos DB: Capacidad de proceso aprovisionada y unidades de solicitud (RU/s). Microsoft Learn. https://learn.microsoft.com/es-es/azure/cosmos-db/request-units",
        "Microsoft. (2026b). Modelado de datos en Azure Cosmos DB for NoSQL. Microsoft Learn. https://learn.microsoft.com/es-es/azure/cosmos-db/nosql/modeling-data",
        "Microsoft. (2026c). Optimización de costos de procesamiento y almacenamiento en Azure Cosmos DB. Microsoft Learn. https://learn.microsoft.com/es-es/azure/cosmos-db/optimize-cost-throughput",
        "Python Software Foundation. (2026). The Python standard library and asynchronous I/O (asyncio). https://docs.python.org/3/library/asyncio.html",
        "Redis Ltd. (2026). Architecture patterns: Caching strategies and TTL with Redis. Redis Documentation. https://redis.io/docs/manual/patterns/",
        "Unión Europea. (2016). Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo (Reglamento General de Protección de Datos - RGPD). Diario Oficial de la Unión Europea. https://eur-lex.europa.eu/eli/reg/2016/679/oj"
    ]

    for ref in refs:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5) # Sangría francesa APA 7
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = "Arial"
        r_ref.font.size = Pt(10)
        r_ref.font.color.rgb = RGBColor(30, 41, 59)

    output_filename = "PROY_U3_Final_Bacab_William_Completo.docx"
    doc.save(output_filename)
    print(f"[OK] Documento enriquecido con 11 evidencias visuales generado: {output_filename}")

if __name__ == "__main__":
    build_document()
