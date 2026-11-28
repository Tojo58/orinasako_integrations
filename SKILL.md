---
name: orinasako-integrations
description: Maintenir et valider les packages clients MCP d’Orinasako sans dupliquer le serveur.
---
# Maintenance
Lire AGENTS.md. Mettre à jour la version du manifeste OpenAI et la reporter dans les manifestes Claude Code et Gemini CLI. Réutiliser le skill canonique du plugin (copie contrôlée par tests). Vérifier les schémas des plateformes avant publication. Exécuter les tests locaux et la génération ZIP. Documenter les contrôles non exécutés. Ne jamais publier de secrets ni inventer un identifiant d’application enregistré.

Maintenir la cohérence des capacités Read/Write et des scopes métier mcp:read et mcp:write. Ne pas activer les scopes système dans le plugin public. Préserver le consentement, les confirmations et l’idempotence du serveur. Ne pas déclarer un outil d’écriture disponible sans découverte réelle.
