# Recette de validation — non exécutée sur le serveur

Utiliser un compte fictif, un espace A autorisé et un espace B non autorisé. Vérifier dans chaque client les outils réellement publiés ; ne pas inventer de résultats.

| Cas | Attendu |
| --- | --- |
| OAuth | Consentement explicite, scope lecture, choix de l’espace |
| Recherche actif | Actifs de test de A uniquement |
| Recherche CRM | Tiers de test de A uniquement |
| Recherche produit | Résultats bornés |
| Indicateurs ventes | Agrégats corrects, aucune mutation |
| Catalogue médiathèque | Œuvres autorisées, aucun fichier privé |
| Outil non consenti | Absent ou refusé |
| Tentative espace B | Refus, aucune fuite |
| Révocation | Nouvel appel refusé |
| Tentative mutation | Refus avec un jeton de lecture |

Consigner la date, plateforme, version réelle Gateway, statut et preuve expurgée pour chaque cas. Aucun test sur données client. Aucun accès de production sans autorisation.
