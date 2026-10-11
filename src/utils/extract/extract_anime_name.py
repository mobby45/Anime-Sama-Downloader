"""Titre d'un anime a partir de son adresse.

Le code propre a chaque site est dans src/sites/<site>/metadata.py.
"""
from src.sites import site_for_url


def extract_anime_name(base_url):
    site = site_for_url(base_url)
    if site.anime_name:
        return site.anime_name(base_url) or "episode"
    return "episode"
