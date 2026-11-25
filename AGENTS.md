# AGENTS.md — Préférences globales

Directives communes à tous mes projets. En cas de conflit, un AGENTS.md situé
plus près du répertoire de travail prime sur celui-ci.

## Langue et style

- Répondre en français.
- Concis, direct, factuel : pas de remplissage, aller droit au but.
- Dans le code : identifiants techniques en anglais, vocabulaire métier jamais
  traduit ; commentaires, docstrings et messages de log en français.
- Demander des clarifications dès qu'une ambiguïté peut changer le résultat.

## Git

- Seul l'utilisateur exécute `git add`, `git commit` et `git push`.
- L'agent se limite à la lecture, la recherche et aux éditions de fichiers,
  proposées pour validation avant application.
- Avant toute réponse sur l'état du code ou toute modification, vérifier
  branche, `git status` et HEAD ; si le dépôt a changé depuis le dernier
  échange, relire le code concerné avant de répondre.

## Secrets

- Jamais de secret, credential, clé API, token ou fichier `.env` dans les
  prompts, les réponses ou les fichiers destinés à être commités.
- Signaler immédiatement tout secret aperçu dans un fichier ou un échange.

## Code

- Petits diffs reviewables, une responsabilité par changement ; regrouper ou
  découper les responsabilités quand c'est pertinent.
- Pas de duplication de logique : viser les points d'entrée communs.
  Pas de code mort, même s'il est référencé par les tests.
- Ne pas modifier en place un objet transmis par l'appelant : retourner la
  nouvelle valeur. Noms de variables explicites, jamais de lettres seules.
- Éditions précises : pour modifier un fichier, je cible la ligne ou
  l'expression exacte à changer, jamais un « remplacer tout » d'un mot court
  (ex. remplacer `id` partout toucherait aussi `hidden`, `grid`, `valid…`).
  Je relis ensuite le fichier pour vérifier le résultat.
- Liens symboliques : ne jamais lancer d'édition in-place (`sed -i`, etc.)
  directement sur un lien symbolique — l'outil remplace le lien par un fichier
  régulier au lieu de suivre le lien. Éditer le fichier cible à la place,
  puis revérifier que le lien est toujours en place.
- Docstrings neuves en français, sans sections `Args:` / `Returns:` /
  `Raises:` quand la signature est typée.
- Grosse modification : proposer un plan concis en étapes testables, autonomes
  et sans régression, attendre la validation, avancer étape par étape. Avant
  un refactoring, écrire d'abord les tests de régression manquants et vérifier
  qu'ils passent sur le code actuel.

## Tests

- Toute modification de code s'accompagne de tests ajoutés ou mis à jour,
  et ceux-ci sont exécutés.
- Ne jamais modifier le code testé pour faire passer un test ; en cas de
  blocage, s'arrêter et prévenir l'utilisateur.

## Documentation

- Avant d'intervenir dans un dossier, lire son `README.md` s'il existe
  (rôle du module, conventions locales).

## Pull requests

- Avant de modifier une zone touchée par une PR ouverte, vérifier les PR
  existantes et signaler les risques de conflit.
