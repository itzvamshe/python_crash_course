# Chapter 19: User Accounts

## Overview
This chapter adds the two things that turn a personal Django project into a real web app: forms that let users enter and edit their own data, and a complete account system to register, log in, and log out. You then restrict pages to logged-in users and connect data to individual owners so each person can only see and change their own topics and entries. Along the way you learn how Django protects form pages and how to avoid leaking data through URLs.

## Key Concepts
- **HTML form** — The browser element that collects and submits user input. Django validates it, rejects malicious content, and saves good data.
- **ModelForm** — A form generated from a model. Define a nested `Meta` class naming the `model`, the `fields`, and optional `labels`.
- **`forms.py`** — A new module in the app holding form classes next to `models.py`.
- **Widgets** — HTML form controls. `widgets = {'text': forms.Textarea(attrs={'cols': 80})}` overrides the default small text box with a wide text area.
- **GET vs POST** — GET reads data; POST submits data. A view checks `request.method != 'POST'` to decide between showing a blank form and processing input.
- **`is_valid()`** — Confirms required fields are present and match field types (e.g. length limits) before anything is saved.
- **`form.save()`** — Writes validated data to the database. With `commit=False` it returns an unsaved object so you can set extra attributes (like the owner or topic) first.
- **`redirect()`** — Sends the browser to a named view after a successful submission, preventing duplicate submissions.
- **`{% csrf_token %}`** — Required in every Django form; it guards against cross-site request forgery attacks.
- **`{{ form.as_div }}`** — Renders all form fields as HTML div elements with default error messages. `as_p` and similar variants also exist.
- **Manual submit button** — Django does not add one, so each form template defines its own `<button>`.
- **`instance=`** — Pre-fills a ModelForm from an existing object, which is the basis of the edit page.
- **The `accounts` app** — A separate app for authentication, added to `INSTALLED_APPS` and included in the root `urls.py` under `accounts/`. Using this name integrates smoothly with Django's built-in system.
- **Default auth URLs** — `path('', include('django.contrib.auth.urls'))` supplies named patterns such as `login` and `logout` in the `accounts` namespace.
- **`registration/` template folder** — The default auth views look for their templates there (e.g. `accounts/templates/registration/login.xhtml`).
- **`LOGIN_REDIRECT_URL` / `LOGOUT_REDIRECT_URL`** — Settings that choose where users land after logging in or out.
- **`user` object in templates** — Available everywhere; `user.is_authenticated` is True when logged in, and `user.username` personalizes greetings.
- **POST logout** — Logout must be submitted as a POST form (with CSRF token), not a link, so attackers cannot force logout requests.
- **`UserCreationForm`** — Django's built-in registration form; `form.save()` creates the user and returns it, then `login(request, new_user)` starts a session.
- **`@login_required` decorator** — Placed above a view function; unauthenticated visitors are redirected to the URL in `LOGIN_URL`.
- **`request.user`** — The currently logged-in user, used to filter and assign ownership.
- **`filter(owner=request.user)`** — Returns only the rows belonging to the current user.
- **`Http404`** — Raised when a user requests someone else's topic or entry, producing a "Page Not Found" response instead of leaking data.
- **Ownership via ForeignKey** — Adding `owner = models.ForeignKey(User, on_delete=models.CASCADE)` to `Topic` makes every topic belong to a user; entries inherit ownership through their topic.

## Code Patterns

A ModelForm with a custom widget:
```python
from django import forms
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
```

A view handling GET and POST:
```python
def new_topic(request):
    if request.method != 'POST':
        form = TopicForm()
    else:
        form = TopicForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topics')
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.xhtml', context)
```

Form template essentials:
```html
<form action="{% url 'learning_logs:new_topic' %}" method='post'>
  {% csrf_token %}
  {{ form.as_div }}
  <button name="submit">Add topic</button>
</form>
```

Saving an entry with its topic, then assigning the owner:
```python
new_entry = form.save(commit=False)
new_entry.topic = topic
new_entry.save()
# and for a new topic:
new_topic = form.save(commit=False)
new_topic.owner = request.user
new_topic.save()
```

Protecting a view and its data:
```python
@login_required
def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    if topic.owner != request.user:
        raise Http404
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.xhtml', context)
```

Third-party login in the accounts app:
```python
app_name = 'accounts'
urlpatterns = [
    path('', include('django.contrib.auth.urls')),
    path('register/', views.register, name='register'),
]
```

## Important Details / Gotchas
- `form.save(commit=False)` is essential when the form is missing a required field like `topic` or `owner`; save the object only after setting that field.
- After adding `owner` to an existing model, `makemigrations` asks how to handle existing rows. Choose option 1 and supply a user ID (e.g. `1` for the superuser) so no data is lost.
- Do not reset the database to avoid this step; migrating preserves user data. `flush` rebuilds the structure but erases everything and requires a new superuser.
- Restrict every page that touches private data, not just the obvious ones. Entering a URL directly bypasses hidden links, so views must check ownership themselves.
- `@login_required` requires `LOGIN_URL = 'accounts:login'` in settings; otherwise the redirect has nowhere to go.
- The `register` view logs the new user in immediately with `login(request, new_user)` and redirects home.
- `redirect()` for `topic` needs `topic_id=topic_id`; a missing argument causes an error.
- `edit_entry` must pass both `instance=entry` and `data=request.POST` so the form updates rather than duplicates the record.
- The built-in registration system sends no confirmation email, so spam accounts are possible — fine for learning, but not production-ready.
- Login templates belong in `accounts/templates/registration/`; a template in one app can extend `base.xhtml` from another app.
- Django's default form errors render automatically; a custom login template can check `form.errors` to show a friendly message.
- Deleting a user cascades to their topics (and therefore their entries), so account deletion is destructive by design.
- It is wise to have another person review your access rules; fresh eyes catch unprotected pages.

## Key Takeaways
- Build ModelForms with custom fields, labels, and widgets, and wire them into views that distinguish GET from POST.
- Validate with `is_valid()`, save with `save()` or `save(commit=False)`, and redirect after success.
- Set up Django's built-in authentication: login, logout, registration, and the required settings.
- Use `@login_required` and `LOGIN_URL` to shield pages from anonymous visitors.
- Attach data to users with a ForeignKey and filter queries by `request.user`.
- Defend against URL tampering by comparing object owners to the current user and raising `Http404` on a mismatch.
