# Kuryer çatdırılma izləməsi

Sifarişlərin, kuryerlərin və çatdırılma statuslarının izlənməsi üçün kiçik proqram (HTTP API).

## Texnologiyalar

- Python
- FastAPI
- SQLite (verilənlər bazası)
- pytest (testlər)
- Docker

## Layihəni işə salmaq

Kompüterdə Docker quraşdırılmış və açıq olmalıdır. Layihənin qovluğunda bir əmr yazılır:

```
docker compose up --build
```

Proqram http://127.0.0.1:8000 ünvanında qalxır. Yoxlamaq üçün brauzerdə http://127.0.0.1:8000/health açılır, `{"status":"ok"}` görünməlidir.

## Testləri işə salmaq

Layihənin qovluğunda ayrı-ayrı yazılır:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest --cov=src
```

## Qovluqlar

- docs: sənədlər (arxitektura qərarları, diaqramlar)
- src: proqramın kodu
- tests: testlər