"""Reglage TLS : annoncer la courbe prime256v1 (celle d'un navigateur classique).

Certains serveurs de flux video (le CDN de Vidzy, vidzy.cc) refusent avec un `403`
les connexions dont l'empreinte TLS est celle de Python/OpenSSL par defaut, alors
qu'un navigateur ou curl passent. Ce n'est ni le Referer, ni le User-Agent : c'est la
liste des courbes proposees a l'ouverture de la connexion. En annoncant prime256v1,
la meme requete recoit `200`. Aucun site n'est penalise par ce choix : P-256 est
accepte partout.

Appeler apply() une fois (idempotent) avant les requetes.
"""

_CURVE = "prime256v1"
_done = False


def apply():
    global _done
    if _done:
        return
    _done = True
    try:
        import requests.adapters as _adapters
        ctx = getattr(_adapters, "_preloaded_ssl_context", None)
        if ctx is not None:
            ctx.set_ecdh_curve(_CURVE)

        import urllib3.util.ssl_ as _ssl_util
        original = _ssl_util.create_urllib3_context

        def create_urllib3_context(*args, **kwargs):
            context = original(*args, **kwargs)
            try:
                context.set_ecdh_curve(_CURVE)
            except Exception:
                pass
            return context

        _ssl_util.create_urllib3_context = create_urllib3_context
        try:
            import urllib3.connection as _connection
            if hasattr(_connection, "create_urllib3_context"):
                _connection.create_urllib3_context = create_urllib3_context
        except Exception:
            pass
    except Exception:
        # un reglage de confort : ne jamais empecher le programme de demarrer
        pass
