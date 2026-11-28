# Publication

## OpenAI
1. Importer le ZIP généré dans https://platform.openai.com/plugins et sélectionner la soumission avec MCP distant.
2. Configurer `https://mcp.orinasako.com/mcp`, OAuth avec DCR et scopes `mcp:read` et `mcp:write`. Utiliser la découverte des métadonnées ; aucun secret dans le package.
3. Vérifier identité, domaine, liens légaux, logo et description. Enregistrer l’application de connexion dans le portail ; scanner les outils réels. Une app enregistrée possède un identifiant attribué par OpenAI, jamais généré localement.
4. Tester connexion, consentement, lecture, écriture, confirmations, idempotence, permissions et révocation avec un compte de démonstration. Vérifier que le snapshot public est limité aux capacités destinées à ce public. Si le serveur expose des scopes/outils d’administration au client public, bloquer la soumission jusqu’à validation de leur isolation côté serveur.
5. Remplir la recette, transmettre les preuves demandées et soumettre manuellement. Publier seulement après approbation.

## Claude / Gemini
Créer un connecteur distant avec la même URL et les mêmes liens légaux. Tester OAuth, la liste des outils, les permissions et la révocation. Vérifier la négociation effective des scopes métier de lecture et d’écriture, sans scopes système ; demander un nouveau consentement aux utilisateurs disposant uniquement d’un jeton de lecture. Soumettre séparément via https://claude.ai/directory/manage et https://developers.google.com/connected-apps/ selon éligibilité. Les packages CLI ne publient pas les connecteurs web automatiquement.

## MCP Registry
Si souhaité, générer le manifeste Registry à partir de la version réelle de Gateway publiée et vérifier la propriété du namespace `com.orinasako/orinasako`. Ne pas utiliser la version de ce package comme version de la Gateway.

## Liens
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/deploy/app-review
- https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
- https://geminicli.com/docs/extensions/reference/

## Préparation OpenAI 0.2.1

Le manifeste inclut les quatre liens de fiche, le logo, la licence et les notes de version. Renseigner dans le portail les cinq cas positifs et trois négatifs après les avoir exécutés sur les outils effectivement scannés (inclure les écritures disponibles). Fournir un compte fictif dédié et une vidéo accessible ; ne pas inscrire d’identifiants dans le ZIP. Ne pas inventer de nom d’outil ni de résultat. Vérifier les liens publics, le domaine et la conformité des annotations de lecture/écriture avant soumission.
