# Chapter 18: Getting Started with Django

## Overview
This chapter introduces Django, Python's most popular web framework, and builds the foundation of a project called Learning Log — an online journal for tracking topics and entries. You write a short spec, set up a virtual environment, create the project and an app, define database models, populate data through Django's admin site, and then build real pages using URLs, views, and templates. It establishes the request-to-page workflow that the next two chapters extend.

## Key Concepts
- **Web framework** — A set of tools for building interactive web applications. Django handles page requests, database access, user management, and more.
- **Spec** — A written description of a project's goals, functionality, and interface that keeps development focused. Learning Log's spec: users log topics and journal entries; the home page invites registration or login; logged-in users create topics, add entries, and read/edit them.
- **Virtual environment** — An isolated place to install packages per project, created with `python -m venv ll_env`. Activated with `source ll_env/bin/activate`; `deactivate` leaves it. It is essential for clean deployment later.
- **`django-admin startproject ll_project .`** — Creates the project. The trailing dot matters: it produces a deployment-friendly directory layout. Without it you may hit configuration issues when deploying.
- **Project structure** — `manage.py` runs management commands; `ll_project/settings.py` controls Django's configuration; `ll_project/urls.py` maps URLs to pages; `wsgi.py` helps serve files; `asgi.py` is also generated.
- **Database and migrations** — Django stores project data in a database. `python manage.py migrate` applies "migrations" that bring the database in line with the project. The first run creates `db.sqlite3`, a single-file SQLite database ideal for simple apps.
- **Development server** — `python manage.py runserver` serves the project at `http://127.0.0.1:8000/` (localhost), visible only on your machine. Stop it with CTRL-C; use a higher port if one is in use.
- **App** — A project is a group of apps. `python manage.py startapp learning_logs` creates `models.py`, `admin.py`, `views.py`, `tests.py`, `apps.py`, and a `migrations/` folder.
- **Model** — A class that tells Django how to store data; it inherits from `models.Model` and has fields and methods.
- **Field types** — `CharField(max_length=...)` for short text, `TextField()` for unlimited text, `DateTimeField(auto_now_add=True)` for automatic timestamps.
- **`__str__()`** — Tells Django how to display a model instance in the admin site and shell.
- **`INSTALLED_APPS`** — In `settings.py`, lists active apps. Your own apps go before the default apps so you can override default behavior.
- **`makemigrations` / `migrate`** — The three-step cycle for any model change: edit `models.py`, run `makemigrations app_name`, then `migrate`.
- **Admin site** — A built-in interface for site administrators, reached at `/admin/`. A **superuser** has all privileges and is created with `createsuperuser` (username, optional email, password twice).
- **Password hashing** — Django stores a hash derived from the password, not the password itself, and compares hashes at login.
- **Registering models** — In `admin.py`, `admin.site.register(Model)` makes a model manageable through the admin site.
- **Many-to-one relationship / ForeignKey** — `models.ForeignKey(Topic, on_delete=models.CASCADE)` links many entries to one topic. `CASCADE` means deleting a topic deletes its entries (a cascading delete).
- **`Meta` class** — Nested inside a model for extra configuration; `verbose_name_plural = 'entries'` avoids "Entrys".
- **Django shell** — `python manage.py shell` opens an interpreter for exploring the database. `Model.objects.all()` returns a queryset; `.get(id=1)` fetches one object; `topic.entry_set.all()` follows a foreign key backwards.
- **URL → view → template** — The three stages of a page. A URL pattern matches a request; a view function gathers data; a template lays out the HTML.
- **`path()`** — Takes a route string, a view function, and a `name` for reverse lookup.
- **`include()` and namespaces** — The project `urls.py` includes each app's `urls.py`; `app_name` gives links a namespace like `learning_logs:index`.
- **View and `render()`** — A view receives `request` and returns a response; `render(request, template, context)` builds the page.
- **Context** — A dictionary whose keys become template variables.
- **Template inheritance** — A `base.xhtml` holds shared elements and defines `{% block content %}`; child templates start with `{% extends %}` and fill the block.
- **Template tags and variables** — `{% %}` for logic (url, for, if), `{{ }}` for values, and `|` for filters.
- **Template filters** — `date:'M d, Y H:i'` formats timestamps; `linebreaks` preserves paragraph breaks.
- **URL parameters** — `path('topics/<int:topic_id>/', ...)` captures an integer and passes it to the view.
- **Numerical loop variables** — In templates every `{% for %}` needs `{% endfor %}`, and `{% empty %}` handles an empty list.

## Code Patterns

Two models in `models.py`:
```python
from django.db import models

class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
```

App URLs with a captured parameter:
```python
app_name = 'learning_logs'
urlpatterns = [
    path('', views.index, name='index'),
    path('topics/', views.topics, name='topics'),
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]
```

View with a context dictionary:
```python
def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.xhtml', context)
```

Template inheritance:
```html
{% extends 'learning_logs/base.xhtml' %}

{% block content %}
  <p>Topic: {{ topic.text }}</p>
  <ul>
  {% for entry in entries %}
    <li><p>{{ entry.date_added|date:'M d, Y H:i' }}</p>
        <p>{{ entry.text|linebreaks }}</p></li>
  {% empty %}
    <li>There are no entries for this topic yet.</li>
  {% endfor %}
  </ul>
{% endblock content %}
```

## Important Details / Gotchas
- Forgetting the dot in `startproject` creates an extra nested directory and causes deployment problems; delete the generated files (except `ll_env`) and rerun.
- Inside an active virtual environment, use `python manage.py ...` even if you normally type `python3`; `python` points to the interpreter that created the environment.
- The template folder is deliberately nested (`learning_logs/templates/learning_logs/`) so Django can disambiguate templates across many apps.
- A missing `learning_logs.urls` error usually clears up after stopping and restarting `runserver`.
- `topic.id` retrieves a value; `topic_id` is the variable holding that value. Confusing them is a common source of errors.
- Query in the shell first: it gives much faster feedback than editing views and templates.
- Restart the shell after changing models, and exit with CTRL-D (CTRL-Z then ENTER on Windows).
- `Entry.__str__()` returns only the first 50 characters plus an ellipsis to keep the admin interface readable.
- Only the admin site is meant for administrators; Chapter 19 replaces it with user-facing forms.
- Template files commonly use two-space indentation because they nest more deeply than Python files.

## Key Takeaways
- Create and activate a virtual environment, install Django, and start a project and app with the correct directory structure.
- Define models with appropriate field types and relationships, then migrate the database in the edit → `makemigrations` → `migrate` cycle.
- Create a superuser, register models in `admin.py`, and enter initial data through the admin site.
- Explore data in the Django shell using querysets, `get()`, and reverse foreign-key access.
- Build pages by defining URL patterns, writing view functions that supply a context, and rendering templates that inherit from a base template.
- Capture URL parameters and use template tags and filters to display dynamic data consistently across a site.
