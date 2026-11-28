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

L’utilisateur doit se connecter à Orinasako, choisir un espace et consentir aux outils autorisés. Le plugin prend en charge la lecture et l’écriture métier (`mcp:read`, `mcp:write`). ChatGPT/Codex et Gemini CLI demandent ces deux scopes ; pour les autres clients, la négociation OAuth dépend de leur implémentation et des métadonnées du serveur. Vérifier les scopes réellement accordés, reconnecter avec un nouveau consentement si nécessaire, et ne pas demander de scopes d’administration système. Un skill n’est pas une barrière de sécurité : Orinasako vérifie les permissions, le consentement, l’espace et les outils à chaque appel. Les écritures ne sont possibles que pour les outils effectivement publiés. Les opérations sensibles ou destructives nécessitent les confirmations applicables ; respecter également l’idempotence côté serveur.

## Publication

Voir `docs/publication.md` et `docs/recette.md`. Les packages sont préparés, pas approuvés ni publiés. La compatibilité réelle et la disponibilité du serveur restent à vérifier avec un compte de test autorisé.

## Provenance

Contrats consultés : `Tojo58/orinasako.com`, branche `dev`, `docs/mcp-architecture.md` et `docs/mcp-directory-publication.md`. Logo : chemins vectoriels visibles de `packages/app-shared/public/icons/icon.svg`, blob `e976a42023281eb623fb647f3731ecb3f8b3ac48`. L’image de référence cachée a été retirée, puis le SVG a été rendu en PNG carré sur fond blanc.

Aucun secret ou source métier n’est embarqué.

## Licence

Le code et la documentation de ce dépôt sont distribués sous [Apache License 2.0](LICENSE), SPDX `Apache-2.0`. Voir [NOTICE](NOTICE) pour les mentions d’attribution. Le nom et le logo officiel Orinasako restent protégés ; les fichiers du logo ne sont pas couverts par la licence logicielle et peuvent accompagner les distributions à l’identique à titre d’attribution, sans suggérer une affiliation officielle. Cette licence ne s’étend pas au serveur MCP, au dépôt `orinasako.com` ni aux données des utilisateurs.
