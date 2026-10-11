"""Titres alternatifs d'un anime (utiles pour l'identifier sur TVDB / IMDb).

Le code propre a chaque site est dans src/sites/<site>/metadata.py.
"""
from src.sites import site_for_url


def fetch_alt_titles(base_url, headers=None):
    site = site_for_url(base_url)
    if site.alt_titles:
        return site.alt_titles(base_url, headers)
    return []
