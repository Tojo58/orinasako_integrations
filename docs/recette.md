# Recette de validation — non exécutée sur le serveur

Utiliser un compte fictif, un espace A autorisé et un espace B non autorisé. Vérifier dans chaque client les outils réellement publiés ; ne pas inventer de résultats.

| Cas | Attendu |
| --- | --- |
| OAuth | Consentement explicite, scopes métier lecture et écriture, choix de l’espace |
| Recherche actif | Actifs de test de A uniquement |
| Recherche CRM | Tiers de test de A uniquement |
| Recherche produit | Résultats bornés |
| Indicateurs ventes | Agrégats corrects, aucune mutation |
| Catalogue médiathèque | Œuvres autorisées, aucun fichier privé |
| Outil non consenti | Absent ou refusé |
| Tentative espace B | Refus, aucune fuite |
| Révocation | Nouvel appel refusé |
| Écriture autorisée | Création ou modification d’une ressource fictive via un outil réellement publié, puis lecture de contrôle |
| Mutation non consentie | Refus avec un jeton de lecture ou sans permission métier |
| Suppression sensible | Confirmation exigée ; annulation sans effet ; confirmation serveur à usage unique si requise |
| Rejeu de mutation | Pas de doublon ; respect du mécanisme d’idempotence du provider |
| Connexion ancienne | Nouveau consentement avant l’écriture, sans élévation implicite |
| Administration système | Aucun scope système demandé par le plugin public |
| Outil d’écriture absent | Indisponibilité annoncée, aucune mutation simulée |

Consigner la date, plateforme, version réelle Gateway, statut et preuve expurgée pour chaque cas. Aucun test sur données client. Aucun accès de production sans autorisation.
