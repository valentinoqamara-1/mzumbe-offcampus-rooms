# Mzumbe Off-Campus Rooms

Website rahisi ya kuwaunganisha wanafunzi wa Mzumbe University na wenye vyumba vya kupangisha karibu na chuo (off-campus). Inalenga kupunguza utegemezi wa madalali kwa kutoa taarifa wazi za vyumba, bei, na mawasiliano ya moja kwa moja.

## Kile kinachofanya (MVP)

- **Wanafunzi**: kutafuta na kuchuja vyumba (eneo, bei, aina ya chumba, huduma), kuona maelezo kamili, picha, na kuwasiliana na mwenye nyumba (simu/WhatsApp) au kuacha ombi.
- **Wenye vyumba (landlords)**: kujisajili, kuingia, kuweka vyumba (picha, bei, eneo, huduma, masharti), kuhariri/kufuta, na kuona maombi ya wanafunzi.
- **Admin**: kusimamia wenye nyumba, vyumba, picha, na maombi kupitia Django admin (ikiwemo kuthibitisha/kuapprove tangazo).

## Tech stack

- **Backend:** Django (Python)
- **Frontend:** Django templates + CSS (responsive, hakuna framework nzito)
- **Database:** SQLite (default, rahisi kwa kuanza)
- **Uploads:** Pillow (picha za vyumba)

## Muundo wa project

```text
mzumbe_offcampus/
  manage.py
  requirements.txt
  config/           # settings, urls, wsgi/asgi
  listings/         # app kuu: models, views, forms, admin
  templates/        # HTML templates
  static/css/       # styles
  media/            # uploaded room images (generated at runtime)
```

## Jinsi ya kuendesha (local)

1. Ingia kwenye folder ya project:
   ```bash
   cd /home/valentino/mzumbe_offcampus
   ```
2. Tengeneza virtual environment na uweke dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Fanya migrations na uunde admin:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```
4. Washa server:
   ```bash
   python manage.py runserver
   ```
5. Fungua:
   - Website: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Jinsi ya kutumia

- **Mwenye nyumba:** bonyeza "Sajili kama Mwenye Nyumba" -> jaza taarifa -> Dashboard -> "Ongeza chumba".
- **Mwanafunzi:** fungua "Tafuta Chumba" -> chuja kwa eneo/bei/huduma -> fungua tangazo -> piga simu/WhatsApp au tuma ombi.
- **Admin:** ingia `/admin/` kuthibitisha (approve) matangazo au kusimamia data.

## Vidokezo vya maendeleo (baadaye)

- Kuthibitisha namba za simu (OTP) na ku-verify wenye nyumba.
- Ramani (Google Maps) na umbali halisi kutoka Mzumbe.
- Mfumo wa "favorite/save room" kwa wanafunzi.
- Notification (SMS/WhatsApp/email) kwa mwenye nyumba ombi likifika.
- Multi-language (SW/EN) kamili.
- Deployment (k.m. Render/Railway/VPS) + Postgres + object storage kwa picha.
