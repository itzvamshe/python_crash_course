# Chapter 20: Styling and Deploying an App

## Overview
This final chapter makes Learning Log look professional and puts it on the public internet. You style the project with Bootstrap through the `django-bootstrap5` app, restyling the base template, navigation bar, home page, and each content page. Then you deploy to Platform.sh using Git, add configuration files, adapt `settings.py` for production, create a live superuser, turn off debug output, and add custom 404 and 500 error pages.

## Key Concepts
- **Bootstrap** — A large collection of CSS and JavaScript tools plus ready-made templates that make apps look consistent on phones and desktops.
- **`django-bootstrap5`** — A third-party Django app that installs Bootstrap assets and exposes template tags. Added under a "Third party apps" section in `INSTALLED_APPS`, after your apps but before Django's defaults.
- **Template tags from Bootstrap** — `{% load django_bootstrap5 %}`, `{% bootstrap_css %}`, `{% bootstrap_javascript %}`, `{% bootstrap_form form %}`, and `{% bootstrap_button %}`.
- **Navbar template** — Bootstrap's Navbar example builds the top navigation. Selectors like `navbar`, `navbar-expand-md`, `navbar-light`, `bg-light`, `mb-4`, and `border` set its behavior and appearance.
- **Selectors and `<div>` / `<span>`** — Selectors determine which elements a style applies to. Divs create block sections; spans style inline pieces of text such as the username greeting.
- **Responsive collapse** — The `navbar-toggler` button and `collapse navbar-collapse` container turn the bar into a drop-down menu on narrow screens.
- **`ms-auto`** — A margin-start selector that pushes the account links to the right side of the bar.
- **Jumbotron** — A large, prominent home-page box for a headline, description, and call to action. Built from styled divs with `p-3`, `bg-light`, `border`, `rounded-3`, and a `btn btn-primary btn-lg` link.
- **Bootstrap components** — `list-group` for topic lists, `card` for entries, `card-header` and `card-body` for their parts.
- **Spacing utilities** — `p`/`pb`/`py` control padding, `m`/`mb`/`mt` control margins; the number sets the size.
- **`page_header` block** — A second block added to `base.xhtml` so pages can supply their own headings above the content block.
- **Deployment** — Publishing the project to a remote server so anyone can use it.
- **Platform.sh** — A hosting platform with a free trial. The CLI is installed via a `curl ... | php` command (use WSL or Git Bash on Windows).
- **`platformshconfig`** — A package that detects whether code is running locally or on Platform.sh, so settings can branch automatically.
- **`requirements.txt`** — Generated with `pip freeze > requirements.txt`; lists exact package versions so the server rebuilds the same environment.
- **`requirements_remote.txt`** — Production-only packages: `gunicorn` (replaces the development server) and `psycopg2` (lets Django talk to Postgres).
- **YAML configuration** — `.platform.app.yaml`, `.platform/routes.yaml`, and `.platform/services.yaml` are human-readable config files. Leading dots make them hidden files.
- **`.platform.app.yaml`** — Declares project name, Python version, database relationship, the `gunicorn` start command, static-file handling, disk size, mounts, and build/deploy hooks.
- **Hooks** — `build` installs requirements and runs `collectstatic`; `deploy` runs `migrate` on every deployment.
- **`routes.yaml`** — Routes the main URL to the app and redirects `www.` to the bare domain.
- **`services.yaml`** — Declares the Postgres database service.
- **Git** — Version control that snapshots the project. `git init`, `git add .`, `git commit -am "message"`, and `git status` are the core commands.
- **`.gitignore`** — Excludes `ll_env/`, `__pycache__/`, and `*.sqlite3` so secrets, caches, and local databases are never pushed.
- **`DEBUG = False`** — Must be set on the live server; otherwise Django error pages reveal sensitive internals.
- **Custom error pages** — `templates/404.xhtml` and `templates/500.xhtml` in the project root, enabled by adding `BASE_DIR / 'templates'` to `TEMPLATES['DIRS']`.
- **404 vs 500** — 404 means the requested object doesn't exist (code is usually fine); 500 means your code raised an error.

## Code Patterns

Loading Bootstrap and building the navbar skeleton:
```html
<head>
  <title>Learning Log</title>
  {% load django_bootstrap5 %}
  {% bootstrap_css %}
  {% bootstrap_javascript %}
</head>
<body>
  <nav class="navbar navbar-expand-md navbar-light bg-light mb-4 border">
    <div class="container-fluid">
      <a class="navbar-brand" href="{% url 'learning_logs:index' %}">Learning Log</a>
    </div>
  </nav>
```

Page header and content blocks:
```html
<main class="container">
  <div class="pb-2 mb-2 border-bottom">
    {% block page_header %}{% endblock page_header %}
  </div>
  <div>{% block content %}{% endblock content %}</div>
</main>
```

A styled form page:
```html
{% load django_bootstrap5 %}
<form action="{% url 'accounts:login' %}" method='post'>
  {% csrf_token %}
  {% bootstrap_form form %}
  {% bootstrap_button button_type="submit" content="Log in" %}
</form>
```

Card-based entries:
```html
{% for entry in entries %}
  <div class="card mb-3">
    <h4 class="card-header">{{ entry.date_added|date:'M d, Y H:i' }}
      <small><a href="{% url 'learning_logs:edit_entry' entry.id %}">edit entry</a></small>
    </h4>
    <div class="card-body">{{ entry.text|linebreaks }}</div>
  </div>
{% endfor %}
```

Production settings branch:
```python
from platformshconfig import Config
config = Config()
if config.is_valid_platform():
    ALLOWED_HOSTS.append('.platformsh.site')
    DEBUG = False
    STATIC_ROOT = Path(config.appDir) / 'static'
    SECRET_KEY = config.projectEntropy
    db_settings = config.credentials('database')
```

Deployment command sequence:
```bash
pip freeze > requirements.txt
git init
git add .
git commit -am "Ready for deployment to Platform.sh."
platform login
platform create
platform push
platform url
```

## Important Details / Gotchas
- `.platform.app.yaml` and the `.platform/` folder must begin with a dot; without it Platform.sh will not find the configuration and deployment fails.
- `ALLOWED_HOSTS` must include `.platformsh.site`, and `STATIC_ROOT` must be set, or static files and requests break in production.
- Keep `DEBUG = True` locally but override it to `False` inside the `is_valid_platform()` block so live error pages stay generic.
- `SECRET_KEY` should come from the server environment (`config.projectEntropy`), never a hard-coded value in the repository.
- `.gitignore` exists to avoid pushing the virtual environment and — critically — the local SQLite database, which could overwrite live data.
- `requirements_remote.txt` holds only production packages; both files are installed during the build hook.
- `collectstatic` gathers static assets so they can be served efficiently.
- If you see an unexplained error during `platform push`, fix the config file, commit again, and re-push.
- The live database starts empty; create a live superuser via `platform environment:ssh` and `python manage.py createsuperuser`, using a distinct username.
- Custom error templates require adding the root `templates` directory to `TEMPLATES['DIRS']`; otherwise Django keeps using the generic pages.
- After `git add .` for new files, confirm `git status` shows a clean tree before pushing; uncommitted changes never reach the server.
- Free-tier projects may be suspended when idle, so first loads can be slow.
- To tear down a practice deployment, run `platform project:delete` and `git remote remove platform`; this does not affect local files.

## Key Takeaways
- Integrate Bootstrap with `django-bootstrap5` and restructure `base.xhtml` into a navbar, `page_header` block, and `content` block.
- Use Bootstrap's templates and components — jumbotron, list group, cards, buttons — to give every page a consistent, professional look.
- Prepare a project for deployment with `pip freeze`, a production requirements file, and YAML configuration for the app, routes, and services.
- Branch configuration in `settings.py` using `platformshconfig` so local and live environments behave correctly, then manage ongoing changes with a local edit, `git add .`, `git commit -am`, `platform push` loop.
- Track the project with Git, commit a clean working tree, and push to Platform.sh.
- Secure the live app with `DEBUG = False` and custom 404/500 pages, then manage ongoing changes through the commit-and-push cycle.
