"""french-manga : les requetes vers le site, avec le cookie Cloudflare s'il y en a un.

Le site est derriere Cloudflare. Depuis certaines connexions un simple client Python
passe sans rien ; depuis d'autres il recoit un `403` « Just a moment ». Quand
l'utilisateur a colle son cookie cf_clearance (main.py le demande une fois), il est
utilise ici, avec le User-Agent qui l'a obtenu : le cookie n'est valable qu'avec lui.

Le cookie est pose sur `.french-manga.net` : une seule entree pour tous les
sous-domaines (w16, w17...).
"""
import requests

from src.utils.config.config import get_domain_cookies

COOKIE_DOMAIN = "french-manga.net"

# Une adresse du site qui est sous la regle Cloudflare, pour tester le cookie
# (la page d'accueil peut repondre 200 meme avec un cookie expire).
TEST_URL = "https://w16.french-manga.net/engine/ajax/get_seasons.php?title_base=One%20Piece"


def request_args():
    """(en-tetes, cookies) a utiliser. Les en-tetes de l'appelant ne sont jamais repris :
    ils peuvent porter le Cookie d'un autre site, que requests prefererait au notre."""
    headers = {"User-Agent": "Mozilla/5.0"}
    cookies = None
    stored = get_domain_cookies(COOKIE_DOMAIN)
    if stored:
        cf_clearance, stored_headers = stored
        headers["User-Agent"] = stored_headers["User-Agent"]
        cookies = {"cf_clearance": cf_clearance}
    return headers, cookies


def get(url, **kwargs):
    headers, cookies = request_args()
    return requests.get(url, headers=headers, cookies=cookies, **kwargs)


def post(url, **kwargs):
    headers, cookies = request_args()
    return requests.post(url, headers=headers, cookies=cookies, **kwargs)
