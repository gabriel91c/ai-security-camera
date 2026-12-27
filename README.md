# AI Security Camera

Am combinat detectarea mișcării cu detectarea fețelor pentru a filtra alertele trimise prin Telegram.

```mermaid
flowchart LR
    A["Cadre video"] --> B["Mișcare"] --> C["Față detectată"] --> D["Alertă locală sau Telegram"]
```

<p align="center">
  <img src="assets/indicator-de-miscare.png" alt="Masca de mișcare între cadre" width="480">
</p>

## Configurare și utilizare

Camera compară cadre consecutive. Dacă se schimbă peste 2% din pixeli și apare o față, aplicația generează o alertă. Intervalul minim este de 30 de secunde. Trimiterea se activează cu `python main.py --send` după configurarea variabilelor `TELEGRAM_TOKEN` și `TELEGRAM_CHAT_ID`. Apasă Q pentru ieșire.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python main.py
```

## Verificare

Cadre simulate. Trimiterea Telegram rămâne de verificat.
