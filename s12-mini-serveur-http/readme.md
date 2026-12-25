Le TCP s'occupe du transfert fiable  des données alors que le HTTP définit le contenu des échanges web
HTTP est le langage du web

HTTP/1.0 permet d'ouvrir une connexion TCP distincte pour chaque paire requête/réponse HTTP.

la vieille version HTTP/1.0, ton navigateur devait établir une nouvelle connexion réseau (TCP), demander un seul élément, puis raccrocher immédiatement avant de recommencer pour l'élément suivant.

HTTP/1.1 a inventé les connexions persistantes : on garde le même tunnel TCP ouvert pour faire passer plusieurs requêtes et réponses à la suite sans raccrocher.