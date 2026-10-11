"""Description d'un site (une source) : tout ce que le programme sait faire avec lui.

Pour ajouter un site : creer un dossier src/sites/<site>/ avec un __init__.py qui
definit SITE = Site(...), puis l'ajouter a la liste SITES de src/sites/__init__.py.
"""
from dataclasses import dataclass
from typing import Callable, Optional, Pattern, Tuple


@dataclass
class Site:
    key: str                         # nom interne, en minuscules ("franime")
    name: str                        # nom affiche ("FRAnime")
    order: int                       # place dans la liste des resultats de recherche
    domains: Tuple[str, ...] = ()    # morceaux d'adresse qui designent ce site (vide = site par defaut)
    search: Optional[Callable] = None          # (queries, headers) -> [{"title","url","support","site"}]
    expand: Optional[Callable] = None          # (url, headers) -> [{"name": "Saison N", "url": ...}]
    fetch_episodes: Optional[Callable] = None  # (base_url, headers, wanted_episodes) -> {"Lecteur (LANGUE)": [liens]}
    episode_count: Optional[Callable] = None   # (base_url, headers) -> int | None   (facultatif)
    anime_name: Optional[Callable] = None      # (base_url) -> str
    alt_titles: Optional[Callable] = None      # (base_url, headers) -> [str]
    season_info: Optional[Callable] = None     # (base_url) -> "saisonN"
    season_url_pattern: Optional[Pattern] = None   # reconnait une adresse de SAISON
    url_example: str = ""                          # exemple pour le message d'erreur

    def matches(self, url):
        u = (url or "").lower()
        return any(d in u for d in self.domains)
