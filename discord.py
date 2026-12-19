import os
import requests

DISCORD_API = "https://discord.com/api/v10"


def notify(channel_id: str, forum_url: str) -> None:
    headers = {"Authorization": f"Bot {os.environ['BOT']}"}
    base = f"{DISCORD_API}/channels/{channel_id}/messages"

    r = requests.get(f"{base}?limit=1", headers=headers, timeout=10)
    if r.ok and (msgs := r.json()):
        requests.delete(f"{base}/{msgs[0]['id']}", headers=headers, timeout=10)

    requests.post(
        base,
        headers=headers,
        timeout=10,
        json={
            "content": "@everyone\nForum je ažuriran!",
            "components": [{
                "type": 1,
                "components": [{
                    "type": 2,
                    "style": 5,
                    "label": "Otvori forum",
                    "url": forum_url,
                }],
            }],
        },
    ).raise_for_status()