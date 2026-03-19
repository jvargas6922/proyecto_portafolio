# Estructura del Proyecto — Portafolio Django

## Tecnologías utilizadas

- **Django 4.2** — framework backend en Python
- **Bootstrap 5** — grid y utilidades de layout
- **Font Awesome 4.7** — íconos
- **jQuery + plugins** — animaciones y galería (Masonry, Revealator, cbpGridGallery)

---

## Estructura de carpetas principal

```
portafolio/
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── portafolio/          # Configuración del proyecto Django
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   └── core/            # App principal
│       ├── views.py     # Vistas de cada página
│       ├── urls.py      # Rutas URL
│       └── models.py
│
├── templates/           # Todos los HTML del proyecto
│   ├── base.html        # Layout base (herencia)
│   ├── core/            # Templates de cada página
│   │   ├── inicio.html
│   │   ├── nosotros.html
│   │   ├── portafolio.html
│   │   └── contacto.html
│   └── partials/        # Fragmentos reutilizables
│       ├── header.html
│       ├── section_title_page.html
│       ├── section_personal_info.html
│       ├── boxes.html
│       ├── skills.html
│       ├── experience_and_education.html
│       ├── section_portafolio.html
│       ├── section_portafolio_details.html
│       ├── section_contact_info.html
│       └── section_contact_form.html
│
└── static/
    ├── css/             # Estilos (Bootstrap, Font Awesome, style.css, skins/)
    ├── js/              # Scripts (jQuery, plugins, custom.js)
    ├── img/             # Imágenes (blog/, projects/)
    └── fonts/           # Fuentes de Font Awesome
```

---

## Sistema de herencia de templates

### `base.html` — Layout principal

Todos los templates de página heredan de este archivo usando `{% extends 'base.html' %}`. Define la estructura HTML completa y expone tres bloques sobreescribibles:

| Bloque | Propósito | Valor por defecto |
|---|---|---|
| `{% block title %}` | Título de la pestaña del navegador | `Mi Sitio` |
| `{% block body_class %}` | Clase CSS del `<body>` | `home` |
| `{% block content %}` | Contenido principal de la página | Placeholder vacío |
| `{% block scripts %}` | Scripts JS al final del body | Todos los scripts |

**Fragmento clave de `base.html`:**
```html
<body class="{% block body_class %}home{% endblock %} light">
```

La clase del body es fundamental porque el archivo `style.css` tiene reglas CSS específicas por sección. Por ejemplo:
- `.about .main-content { ... }` → solo activa si el body tiene clase `about`
- `.portfolio .main-content { ... }` → solo activa si el body tiene clase `portfolio`
- `.contact .contactform { ... }` → solo activa si el body tiene clase `contact`

---

## Templates de página (`templates/core/`)

Cada página sigue exactamente la misma estructura:

```django
{% extends 'base.html' %}        {# hereda el layout base #}
{% load static %}                 {# habilita la tag {% static %} #}
{% block body_class %}CLASE{% endblock %}   {# activa los estilos correctos #}
{% block content %}
    {% include 'partials/...' %} {# incluye fragmentos reutilizables #}
{% endblock %}
```

### `inicio.html`
- **Clase body:** `home`
- **Contenido:** sección hero con imagen, nombre y botón de llamada a acción.
- No utiliza `section_title_page.html` porque su diseño es distinto (pantalla completa).

### `nosotros.html`
- **Clase body:** `about`
- **Parciales incluidos:**
  - `section_title_page.html` → título de página
  - `section_personal_info.html` → datos personales e información de contacto
  - `boxes.html` → estadísticas (proyectos, clientes, experiencia)
  - `skills.html` → gráficos circulares de habilidades
  - `experience_and_education.html` → línea de tiempo de experiencia y educación

### `portafolio.html`
- **Clase body:** `portfolio`
- **Parciales incluidos:**
  - `section_title_page.html` → título de página
  - `section_portafolio.html` → grid de proyectos con efecto hover
  - `section_portafolio_details.html` → slideshow de detalle al hacer clic en un proyecto

### `contacto.html`
- **Clase body:** `contact`
- **Parciales incluidos:**
  - `section_title_page.html` → título de página
  - `section_contact_info.html` → dirección, teléfono, redes sociales
  - `section_contact_form.html` → formulario de contacto

---

## Archivos parciales (`templates/partials/`)

Los parciales son fragmentos HTML reutilizables que se insertan con `{% include %}`. No tienen herencia ni bloques propios.

### `header.html`
Barra de navegación lateral fija (desktop) y menú hamburguesa (móvil). Se incluye directamente en `base.html`, por lo que aparece en todas las páginas automáticamente.

### `section_title_page.html`
Encabezado decorativo de cada sección. Acepta **tres variables** que se pasan con `with` al incluirlo:

| Variable | Descripción | Valor por defecto |
|---|---|---|
| `title_page` | Texto principal del h1 | `ABOUT` |
| `title_span` | Texto resaltado (en span) | `ME` |
| `title_bg` | Texto decorativo de fondo grande | `Resume` |

**Cómo usarlo:**
```django
{% include 'partials/section_title_page.html' with title_page="PORTFOLIO" title_span="MY" title_bg="WORKS" %}
```

Si se omite alguna variable, se aplica el valor por defecto gracias al filtro `|default`.

### `section_personal_info.html`
Lista de datos personales (nombre, rol, email, teléfono, nacionalidad, etc.). Usado en `nosotros.html`.

### `boxes.html`
Cuatro cajas de estadísticas numéricas (proyectos completados, clientes, premios, etc.). Usado en `nosotros.html`.

### `skills.html`
Gráficos circulares animados que muestran el nivel de dominio de cada tecnología. Usa la librería `circle.css`. Usado en `nosotros.html`.

### `experience_and_education.html`
Línea de tiempo dividida en dos columnas: experiencia laboral y formación académica. Cada ítem tiene ícono, fecha, título y descripción. Usado en `nosotros.html`.

### `section_portafolio.html`
Grid de proyectos con efecto hover (usando `jquery.hoverdir.js` y `cbpGridGallery.js`). Cada ítem abre el detalle del proyecto. Usado en `portafolio.html`.

### `section_portafolio_details.html`
Slideshow a pantalla completa que se activa al hacer clic en un proyecto del grid. Usado en `portafolio.html`.

### `section_contact_info.html`
Columna izquierda del formulario: íconos de contacto (teléfono, email, ubicación) y enlaces a redes sociales. Usado en `contacto.html`.

### `section_contact_form.html`
Formulario HTML con campos de nombre, email, asunto y mensaje, más botón de envío. Usado en `contacto.html`.

---

## Flujo de una petición

```
Usuario visita /nosotros/
        │
        ▼
urls.py → views.nosotros()
        │
        ▼
render(request, 'core/nosotros.html')
        │
        ▼
nosotros.html extiende base.html
  └─ inyecta body_class = "about"
  └─ inyecta content:
       ├─ include section_title_page.html  (with title_page="ABOUT" ...)
       ├─ include section_personal_info.html
       ├─ include boxes.html
       ├─ include skills.html
       └─ include experience_and_education.html
        │
        ▼
HTML final enviado al navegador con clase "about light" en el body
→ style.css activa reglas .about .* correctamente
```

---

## Regla general para crear una nueva página

1. Crear la vista en `apps/core/views.py`
2. Agregar la ruta en `apps/core/urls.py`
3. Crear el template en `templates/core/nueva_pagina.html` con esta estructura:

```django
{% extends 'base.html' %}
{% load static %}
{% block body_class %}CLASE_CSS{% endblock %}
{% block content %}
    {% include 'partials/section_title_page.html' with title_page="TITULO" title_span="SUB" title_bg="BG" %}

    <section class="main-content revealator-slideup revealator-once revealator-delay1">
        <div class="container">
            <!-- contenido aquí -->
        </div>
    </section>
{% endblock %}
```

Las clases CSS disponibles para `body_class` son: `home`, `about`, `portfolio`, `contact`, `blog`.
