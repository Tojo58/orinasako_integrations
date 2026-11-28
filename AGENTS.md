# Orinasako Integrations
- Travailler exclusivement sur dev. Ne pas pousser sur main ni déclencher de publication sans autorisation.
- Lire le SKILL.md et les instructions du monorepo Orinasako avant tout changement de contrat.
- Le serveur canonique est https://mcp.orinasako.com/mcp. Ne pas dupliquer OAuth, catalogue d’outils, données ou logique métier.
- L’intégration publique cible mcp:read et mcp:write, sans scopes administratifs ; les permissions réelles sont toujours vérifiées côté serveur. Aucune clé API ou donnée client dans le dépôt.
- Valider avec `python3 -m unittest discover -s tests -v` et `python3 scripts/package.py`.
- Aucun appel de production ou soumission automatisée. La version du package est indépendante de celle de la Gateway ; pour le MCP Registry, utiliser uniquement la version Gateway réellement publiée.
