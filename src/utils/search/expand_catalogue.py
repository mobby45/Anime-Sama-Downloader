"""Saisons d'un anime.

Le code propre a chaque site est dans src/sites/<site>/seasons.py ; ici il ne reste
que l'aiguillage : le site est reconnu par son adresse.
"""
from src.sites import site_for_url

# Anciens noms, conserves pour les modules qui les importent encore (main.py, le fallback).
from src.sites.nakanime.crypto import NAKANIME_DOMAIN, cO, derive_nakanime_key, decode_nakanime_response
from src.sites.nakanime.seasons import expand_nakanime_url
from src.sites.franime.seasons import (
    extract_franime_id, extract_franime_season, find_franime_anime, extraire_numero,
    trouver_position_saison, expand_franime_url,
)
from src.sites.french_manga.seasons import (
    get_frenchmanga_seasons, extract_frenchmanga_title_base, expand_frenchmanga_url,
)
from src.sites.anime_sama.seasons import is_valid_season, is_real_url, get_matches_from_page


def expand_catalogue_url(url, headers=None):
    site = site_for_url(url)
    return site.expand(url, headers) if site.expand else []
