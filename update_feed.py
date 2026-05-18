from pathlib import Path
from datetime import datetime

# Archivo que TradingView/tu proceso usará como fuente base
FEED_FILE = Path("news_feed.txt")

# Noticias manuales de prueba.
# Más adelante aquí conectamos Trading Economics API.
news = [
    {
        "currency": "USD",
        "datetime_ny": "2026-05-18 08:30",
        "event": "Core CPI m/m",
        "actual": "0.3%",
        "forecast": "0.2%",
        "previous": "0.1%",
        "impact": "high",
    },
    {
        "currency": "USD",
        "datetime_ny": "2026-05-18 10:00",
        "event": "ISM Manufacturing PMI",
        "actual": "51.2",
        "forecast": "50.8",
        "previous": "49.9",
        "impact": "high",
    },
]


def build_line(item: dict) -> str:
    return "|".join([
        item["currency"],
        item["datetime_ny"],
        item["event"],
        item.get("actual", "-"),
        item.get("forecast", "-"),
        item.get("previous", "-"),
        item.get("impact", "medium"),
    ])


def main():
    lines = [
        "# FEED DE NOTICIAS ECONÓMICAS",
        "# Actualizado: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "# DIVISA|FECHA_HORA_NY|EVENTO|ACTUAL|FORECAST|PREVIOUS|IMPACTO",
    ]

    for item in news:
        lines.append(build_line(item))

    FEED_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Feed actualizado: {FEED_FILE.resolve()}")


if __name__ == "__main__":
    main()
