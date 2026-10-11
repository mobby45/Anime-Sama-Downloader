"""Les sites (sources) supportes. Un dossier par site : src/sites/<site>/.

Chaque dossier contient :
    search.py     la recherche
    seasons.py    les saisons d'un anime
    episodes.py   les liens de lecteurs de chaque episode
    metadata.py   le titre de l'anime, ses titres alternatifs, le numero de saison
    __init__.py   SITE = Site(...) : l'assemblage de tout ca (voir base.py)

Pour ajouter un site : creer son dossier, puis l'ajouter a SITES ci-dessous.
"""
from src.sites.base import Site
from src.sites import anime_sama, nakanime, franime, french_manga

# L'ordre est celui de l'affichage. anime_sama est le site par defaut :
# une adresse qu'aucun autre site ne reconnait lui est confiee.
SITES = [anime_sama.SITE, nakanime.SITE, franime.SITE, french_manga.SITE]
DEFAULT_SITE = anime_sama.SITE


def site_for_url(url):
    for site in SITES:
        if site.domains and site.matches(url):
            return site
    return DEFAULT_SITE


def site_by_key(key):
    for site in SITES:
        if site.key == (key or "").lower():
            return site
    return None
