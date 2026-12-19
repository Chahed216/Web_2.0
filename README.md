# technologies_web_2.0 — Gestion des rendez-vous d'un cabinet médical

Projet Django 5.2 (Python 3.12) : projet `GestionCabinetMedical`, applications `AccountApp` et `AppointmentApp`.

## Avec uv

```
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

`uv sync` crée l'environnement `.venv` et installe Django 5.2.

## Sans uv

```
python -m venv env
env\Scripts\activate          # Linux/macOS : source env/bin/activate
pip install "django==5.2.*"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Back-Office : http://127.0.0.1:8000/admin/
