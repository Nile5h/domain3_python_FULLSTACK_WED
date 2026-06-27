# 🐍 Python Full Stack — Flask Learning Tasks

A beginner Flask project exploring HTML pages, routing, and Jinja2 templating.

---

## 📁 Project Structure

```
domain3_python_FULLSTACK_WED/
│
├── task1.html              # Static HTML webpage (standalone, no Flask)
├── task2.py                # Flask app — basic routing + render_template
├── task3.py                # Flask app — Jinja2 template inheritance + dynamic data
│
├── templates/              # Jinja2 HTML templates (used by Flask)
│   ├── base.html           # Base layout template (shared navbar, footer)
│   ├── index.html          # Home page — extends base.html
│   ├── task1copy.html      # Styled standalone page served via /info route
│   └── about.html          # About page template
│
└── static/                 # Static assets served directly by Flask
    └── style.css           # Shared CSS styles for the Flask templates
```

---

## 📄 Task 1 — `task1.html`

> **Type:** Pure HTML + CSS (no Flask, no Python)

A standalone static webpage built with HTML and inline CSS. It demonstrates:

- A **fixed navigation bar** with gradient text and animated underline hover effect
- CSS **Flexbox** layout for page structure
- A **home section**, **about section**, and **footer**
- Custom gradient color palette (`#1B263B`, `#121929`, `#415A77`)

### How to Open
Just double-click `task1.html` in your file explorer — it opens directly in any browser. No server needed.

### Key CSS Features
| Feature | Description |
|---|---|
| `gradient-text` | Orange gradient applied to text using `background-clip: text` |
| `gradient-underline::after` | Animated underline that slides in on hover using `scaleX` transition |
| Fixed navbar | Stays at the top while scrolling using `position: fixed` |

---

## 🌐 Task 2 — `task2.py`

> **Type:** Flask Web App — Basic Routing

A simple Flask application that demonstrates routing and returning both raw HTML strings and a rendered template.

### How to Run
```bash
python task2.py
```
Then open your browser at: **http://127.0.0.1:5000**

### Routes

| Route | Function | Returns |
|---|---|---|
| `/` | `home()` | Inline HTML string with links |
| `/about` | `about()` | Inline HTML string |
| `/info` | `info()` | Renders `templates/task1copy.html` |

### Key Concepts Used
- `Flask(__name__)` — creates the Flask app
- `@app.route(...)` — maps a URL to a Python function
- `render_template()` — loads an HTML file from the `templates/` folder
- `app.run(debug=True)` — runs with auto-reload on code changes

---

## ⚙️ Task 3 — `task3.py`

> **Type:** Flask Web App — Jinja2 Template Inheritance + Dynamic Data

An advanced Flask application demonstrating Jinja2 template inheritance and passing dynamic Python data into HTML.

### How to Run
```bash
python task3.py
```
Then open your browser at: **http://127.0.0.1:5000**

### Routes

| Route | Function | Returns |
|---|---|---|
| `/` | `home()` | Renders `index.html` with dynamic data |
| `/about` | `about()` | Inline HTML string |
| `/info` | `info()` | Renders `task1copy.html` |

### Dynamic Data Passed to Template
```python
render_template('index.html',
    username="John",
    date=datetime.now().strftime("%Y-%m-%d"),
    items=['Apple', 'Banana', 'Orange']
)
```

### Jinja2 Template Inheritance

`base.html` is the **parent layout**. Child templates extend it using `{% extends %}` and fill in named blocks:

```
base.html          <- defines {% block title %} and {% block content %}
  └── index.html   <- extends base.html, fills in title + content blocks
```

**base.html defines:**
```jinja2
{% block title %} My Website {% endblock %}
{% block content %}{% endblock %}
```

**index.html fills them in:**
```jinja2
{% extends "base.html" %}
{% block title %} HomePage {% endblock %}
{% block content %}
  <h1>Welcome, {{ username }}!</h1>
  <p>Today is {{ date }}</p>
  <ul>
    {% for item in items %}
    <li>{{ item }}</li>
    {% endfor %}
  </ul>
{% endblock %}
```

### Key Jinja2 Syntax
| Syntax | Purpose |
|---|---|
| `{{ variable }}` | Output a variable's value |
| `{% block name %}` | Define a replaceable section |
| `{% extends "file" %}` | Inherit from a parent template |
| `{% for x in list %}` | Loop over a list |
| `{% endfor %}` / `{% endblock %}` | Close a block or loop |

---

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.x installed
- `pip` available

### Install Dependencies
```bash
pip install flask
```

Or if using the virtual environment already in this project:
```bash
# Windows — activate the venv
.venv\Scripts\activate

# Then run any task
python task2.py
# or
python task3.py
```

---

## ⚠️ Common Mistakes & Fixes

| Error | Cause | Fix |
|---|---|---|
| `TemplateNotFound: file.html` | HTML file not in `templates/` folder | Move HTML files into the `templates/` directory |
| `TemplateSyntaxError: unknown tag 'blocktitle'` | Missing spaces in Jinja2 tags | Use `{% block title %}` not `{%blocktitle%}` |
| CSS `404` error | CSS file placed in `templates/` instead of `static/` | Move CSS to `static/` folder |
| CSS not linked correctly | Using `href="style.css"` in Flask templates | Use `href="{{ url_for('static', filename='style.css') }}"` |

---

## 📚 Concepts Covered

- [x] Flask app setup and routing (`@app.route`)
- [x] Returning inline HTML from a route
- [x] Rendering HTML templates with `render_template()`
- [x] Jinja2 template inheritance (`extends`, `block`)
- [x] Passing dynamic data from Python to HTML
- [x] Jinja2 loops (`{% for %}`) and variable output (`{{ }}`)
- [x] Flask static files (`static/` folder + `url_for`)
- [x] CSS Flexbox layout
- [x] CSS animations and hover effects

---

*© 2026 NILESH — Python Full Stack Learning Project*
