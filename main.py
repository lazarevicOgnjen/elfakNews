import hashlib
import json
import os
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from discord import notify
from pages import PAGES

STATE_FILE = Path("state.json")
LOGIN_URL = "https://cs.elfak.ni.ac.rs/nastava/login/index.php"


def login(session: requests.Session) -> None:
    res_get = session.get(LOGIN_URL, timeout=15)
    res_get.raise_for_status()

    soup = BeautifulSoup(res_get.text, "html.parser")
    token = soup.find("input", {"name": "logintoken"})

    res_post = session.post(
        LOGIN_URL,
        timeout=15,
        data={
            "username": os.environ["EMAIL"],
            "password": os.environ["PASSWORD"],
            **({"logintoken": token["value"]} if token else {}),
        },
    )
    res_post.raise_for_status()

    if "login/index.php" in res_post.url:
        raise RuntimeError("Moodle login nije uspeo (proveri EMAIL i PASSWORD).")


def main() -> None:
    state = json.loads(STATE_FILE.read_text(encoding="utf-8")) if STATE_FILE.exists() else {}
    changed = False

    with requests.Session() as session:
        session.headers["User-Agent"] = "Mozilla/5.0"

        try:
            login(session)
        except Exception as e:
            print(f"CS LOG IN ERROR: {e}")
            sys.exit(1)

        for name, (url, selector, channel_id) in PAGES.items():
            try:
                r = session.get(url, timeout=15)
                el = BeautifulSoup(r.text, "html.parser").select_one(selector) if r.ok else None
                if not el:
                    print(f"Preskačem {name}")
                    continue

                digest = hashlib.md5(el.get_text(" ", strip=True).encode("utf-8")).hexdigest()
                if state.get(name) != digest:
                    if name in state:
                        notify(channel_id, url)
                    state[name] = digest
                    changed = True
                    print(f"{name} ažuriran!")
            except Exception as e:
                print(f"{name}: {e}")

    if changed:
        STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()