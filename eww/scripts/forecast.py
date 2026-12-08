#!/usr/bin/env python3
"""Print the week's forecast for the calendar window as JSON (for defpoll).

One column per day, from today: the Météo-France sky icon (day variant) and
the highest temperature, the lowest under it; the details in the tooltip. Unreadable forecast: a
single red bug icon, the reason in its tooltip.
"""
import json
import locale
from datetime import datetime

from ha_errors import BUG_ICON, Unreadable, fetch_daily_forecast, number
from weather import CONDITIONS, FORECAST, UNKNOWN_ICON

DAYS = 7


def decimal(value):
    return f"{value:.1f}".replace(".", ",")


def day_column(day):
    moment = datetime.fromisoformat(day["datetime"]).astimezone()
    icon, _, description = CONDITIONS.get(day["condition"], (UNKNOWN_ICON, UNKNOWN_ICON, day["condition"]))
    high = number(day.get("temperature"), FORECAST, "la température prévue")
    details = [f"{moment:%A %-d %B} : {description}", f"Max : {decimal(high)}°"]
    low_text = ""
    if day.get("templow") is not None:
        low = number(day["templow"], FORECAST, "la température minimale prévue")
        details.append(f"Min : {decimal(low)}°")
        low_text = f"{round(low)}°"
    if day.get("precipitation") is not None:
        details.append(f"Précipitations : {decimal(day['precipitation'])} mm")
    if day.get("humidity") is not None:
        details.append(f"Humidité : {day['humidity']}%")
    return {"icon": icon, "text": f"{round(high)}°", "low": low_text, "tooltip": "\n".join(details), "alert": False}


def main():
    # Day and month names in the system language
    locale.setlocale(locale.LC_TIME, "")
    try:
        columns = [day_column(day) for day in fetch_daily_forecast(FORECAST)[:DAYS]]
    except Unreadable as error:
        columns = [{"icon": BUG_ICON, "text": "", "low": "", "tooltip": f"Prévisions : {error}", "alert": True}]
    print(json.dumps(columns, ensure_ascii=False))


main()
