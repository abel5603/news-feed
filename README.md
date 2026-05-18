# news-feed

Feed manual/test para noticias económicas.

## Formato

```txt
DIVISA|FECHA_HORA_NY|EVENTO|ACTUAL|FORECAST|PREVIOUS|IMPACTO
```

Ejemplo:

```txt
USD|2026-05-18 08:30|Core CPI m/m|0.3%|0.2%|0.1%|high
```

## Uso

1. Crear un repositorio en GitHub llamado `news-feed`.
2. Subir estos archivos.
3. Editar `news_feed.txt` manualmente o ejecutar:

```bash
python update_feed.py
```

## Nota

TradingView Pine Script no puede leer GitHub normal directamente con HTTP.
Este feed sirve como base para automatización externa y, si se habilita Pine Seeds, para integrarlo con `request.seed()`.
