# Orinasako Integrations

Packages clients pour le serveur MCP Orinasako existant : `https://mcp.orinasako.com/mcp` (Streamable HTTP + OAuth). Aucun service à déployer, aucun runtime IA supplémentaire.

## Construire et valider

Python 3.10+ ; aucune dépendance pour les tests et le packaging.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/package.py
```

Le ZIP OpenAI est créé dans `dist/`. Le ZIP est destiné au portail de soumission ; il ne crée pas à lui seul une application de connexion enregistrée dans ChatGPT. Configurer et scanner le serveur distant dans le portail, puis tester OAuth et les outils avant la revue. Aucun identifiant d’app fictif n’est inclus.

## Connexion par plateforme

| Client | Configuration |
| --- | --- |
| ChatGPT / Codex | `plugins/orinasako/` ; ZIP à importer via https://platform.openai.com/plugins, option MCP distant ; OAuth DCR |
| Claude (web/desktop) | Connecteur personnalisé : URL MCP ci-dessus ; OAuth natif |
| Claude Code | `claude mcp add --transport http orinasako https://mcp.orinasako.com/mcp` ou package dans `platforms/claude-code/` ; utiliser `/mcp` pour authentifier |
| Gemini | Enregistrement du connecteur via https://developers.google.com/connected-apps/ ; accès soumis aux règles de Google |
| Gemini CLI | `gemini extensions install ./platforms/gemini-cli` ; `/mcp auth orinasako` si nécessaire |
| VS Code | Ajouter les entrées de `platforms/vscode/mcp.json` à `.vscode/mcp.json` |
| Cursor | Ajouter les entrées de `platforms/cursor/mcp.json` à `.cursor/mcp.json` |

L’utilisateur doit se connecter à Orinasako, choisir un espace et consentir aux outils autorisés. Ne pas demander de droits d’administration ou d’écriture. Pour les clients autres qu’OpenAI, vérifier les scopes réellement demandés à l’écran de consentement : un skill n’est pas une barrière de sécurité. Les permissions sont appliquées par Orinasako.

## Publication

Voir `docs/publication.md` et `docs/recette.md`. Les packages sont préparés, pas approuvés ni publiés. La compatibilité réelle et la disponibilité du serveur restent à vérifier avec un compte de test autorisé.

## Provenance

Contrats consultés : `Tojo58/orinasako.com`, branche `dev`, `docs/mcp-architecture.md` et `docs/mcp-directory-publication.md`. Logo : chemins vectoriels visibles de `packages/app-shared/public/icons/icon.svg`, blob `e976a42023281eb623fb647f3731ecb3f8b3ac48`. L’image de référence cachée a été retirée, puis le SVG a été rendu en PNG carré sur fond blanc.

Les droits sur le code et la marque restent à préciser par le propriétaire avant publication publique. Aucun secret ou source métier n’est embarqué.
