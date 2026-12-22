"""Busca as contribuições públicas do último ano e calcula total,
sequência atual e maior sequência. Roda no workflow diário.

Fonte primária: GraphQL do GitHub (com o token do Actions).
Fallback: API pública de contribuições. Se as duas falharem,
mantém o data/analytics.json anterior e não quebra o build.
"""
import json
import os
from datetime import date, timedelta
from pathlib import Path

import requests

ROOT = Path(__file__).parent.parent
OUTPUT = ROOT / "data" / "analytics.json"
USERNAME = os.getenv("GITHUB_USERNAME", "GustavoDEVVV")
TOKEN = os.getenv("GITHUB_TOKEN", "")


def from_graphql():
    if not TOKEN:
        raise RuntimeError("sem token")
    today = date.today()
    query = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          contributionCalendar {
            weeks { contributionDays { date contributionCount } }
          }
        }
      }
    }"""
    response = requests.post(
        "https://api.github.com/graphql",
        headers={"Authorization": f"Bearer {TOKEN}"},
        json={"query": query, "variables": {
            "login": USERNAME,
            "from": f"{today - timedelta(days=364)}T00:00:00Z",
            "to": f"{today}T23:59:59Z",
        }},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    if data.get("errors"):
        raise RuntimeError(str(data["errors"]))
    weeks = (data["data"]["user"]["contributionsCollection"]
             ["contributionCalendar"]["weeks"])
    return [{"date": day["date"], "count": day["contributionCount"]}
            for week in weeks for day in week["contributionDays"]]


def from_public_api():
    response = requests.get(
        f"https://github-contributions-api.jogruber.de/v4/{USERNAME}",
        params={"y": "last"}, timeout=30)
    response.raise_for_status()
    return [{"date": day["date"], "count": day["count"]}
            for day in response.json()["contributions"]]


def compute(days):
    days = sorted(days, key=lambda d: d["date"])
    total = sum(d["count"] for d in days)

    longest = {"days": 0, "start": None, "end": None}
    run_start, run = None, 0
    for day in days:
        if day["count"] > 0:
            run_start = run_start or day["date"]
            run += 1
            if run > longest["days"]:
                longest = {"days": run, "start": run_start,
                           "end": day["date"]}
        else:
            run_start, run = None, 0

    # Sequência atual: hoje zerado ainda não quebra (o dia não acabou)
    index = len(days) - 1
    if index >= 0 and days[index]["count"] == 0:
        index -= 1
    current = {"days": 0, "start": None, "end": None}
    while index >= 0 and days[index]["count"] > 0:
        current["days"] += 1
        current["start"] = days[index]["date"]
        current["end"] = current["end"] or days[index]["date"]
        index -= 1

    return {
        "total_last_year": total,
        "current_streak": current,
        "longest_streak": longest,
        "last_31_days": days[-31:],
        "updated": date.today().isoformat(),
    }


def main():
    for source in (from_graphql, from_public_api):
        try:
            days = source()
            break
        except Exception as error:  # tenta a próxima fonte
            print(f"[aviso] {source.__name__} falhou: {error}")
    else:
        print("[aviso] mantendo data/analytics.json anterior")
        return
    result = compute(days)
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False),
                      encoding="utf-8")
    print(f"[OK] analytics: {result}")


if __name__ == "__main__":
    main()
