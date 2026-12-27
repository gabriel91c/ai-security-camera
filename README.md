# AI Security Camera

[Exemple din prezentări](Exemple%20din%20prezentari/README.md)

Adaptare locală a detectorului de mișcare cu verificarea prezenței unei fețe. Trimiterea este opțională. Activează explicit --send și definește TELEGRAM_TOKEN și TELEGRAM_CHAT_ID pentru destinația proprie. Interval minim 30 de secunde între alerte. Folosește imagini autorizate. Ieși cu Q din fereastra video.

## Pornire cu Python 3.12

Într-un mediu virtual pentru proiect, din acest director, rulează

~~~sh
python -m pip install -r requirements.txt
python main.py
~~~

## Referințe didactice

- Expert Lesson18 RO.pptx • slide-uri 6, 23, 24

[Compară cu fragmentele din prezentare](Fragmente%20din%20lectie.md)

## Verificare

Cadre simulate. Trimiterea Telegram rămâne de verificat. Testele au fost făcute fără dispozitive fizice.
