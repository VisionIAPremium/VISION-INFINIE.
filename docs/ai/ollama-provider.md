# Fournisseur local de modèles — Ollama

**Statut :** guide d'intégration, non activé automatiquement.

## 1. Rôle

Ollama est un runtime local pour télécharger et exécuter des modèles compatibles sur une machine. Ce n'est pas un modèle en soi. Le choix du modèle, sa quantification et sa licence doivent être vérifiés séparément.

Site officiel : https://ollama.com  
Documentation : https://docs.ollama.com/

## 2. Objectif d'intégration

Connecter un modèle local au routeur de modèles de VISION-INFINIE. sans rendre l'application dépendante d'un fournisseur unique.

L'intégration doit respecter les interfaces déjà présentes dans le dépôt. Avant toute modification de code, vérifier :
- le format exact attendu par l'adaptateur OpenAI-compatible existant ;
- le chemin d'API réellement supporté par la version d'Ollama installée ;
- les formats de réponse, erreurs, délais et streaming ;
- les tests unitaires avec réponses simulées.

Ne pas supposer qu'une compatibilité partielle garantit une compatibilité complète.

## 3. Configuration indicative

Le dépôt existant documente les variables suivantes pour son adaptateur compatible OpenAI :

```bash
VISION_INFINIE_PROVIDER=openai-compatible
VISION_INFINIE_BASE_URL=<URL_LOCALE_COMPATIBLE>
VISION_INFINIE_MODEL=<IDENTIFIANT_MODELE_LOCAL>
```

La clé API doit rester absente si le runtime local n'en exige pas. Ne jamais enregistrer de clé, jeton ou secret dans Git.

Les valeurs exactes de l'URL et de l'identifiant modèle doivent être confirmées dans la documentation de la version utilisée et dans les tests de l'adaptateur. Cette page ne configure ni n'active Ollama.

## 4. Choix du modèle

Avant téléchargement :
1. vérifier la mémoire vive, l'espace disque et les capacités CPU/GPU ;
2. commencer par un modèle compact et quantifié ;
3. mesurer la qualité sur un jeu de tâches représentatif ;
4. mesurer latence, consommation mémoire et stabilité ;
5. lire la licence du modèle exact, y compris les variantes distillées.

Les licences peuvent différer entre modèles d'une même famille. Une licence de code open source ne prouve pas automatiquement que les poids du modèle ont les mêmes conditions.

## 5. Tests d'acceptation

- Le mode local fonctionne sans accès réseau externe après installation des composants nécessaires.
- Les erreurs de modèle indisponible sont explicites.
- Les délais d'attente et limites de contexte sont configurables.
- Les tests ne déclenchent aucun téléchargement ni appel payant.
- Le mode déterministe existant reste disponible.
- Les journaux n'exposent ni secrets ni données personnelles.

## 6. Contrôle humain

L'exécution locale d'un modèle ne lui donne aucune permission sur les fichiers, comptes ou services externes. Les actions passent toujours par le Tool Gateway et l'Approval Gate.
