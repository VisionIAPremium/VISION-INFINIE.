# Runtime IA local — Ollama

**Statut :** cible d'intégration, non vérifiée sur l'appareil de l'utilisateur.

## Principe

Ollama doit être traité comme un fournisseur de modèles local derrière l'adaptateur existant. Le système reste indépendant du modèle et conserve un fournisseur déterministe de secours.

## Contrat fournisseur

- Entrée : messages ou prompt, identifiant du modèle, options limitées.
- Sortie : texte, fournisseur, modèle, durée, statut, erreurs structurées.
- Aucun accès direct aux outils sensibles depuis le modèle.
- Le modèle propose ; le moteur de gouvernance autorise ou bloque.

## Configuration prévue

Exemple de configuration locale à adapter après vérification de la version Ollama et du modèle installé :

```env
VISION_INFINIE_PROVIDER=ollama
VISION_INFINIE_BASE_URL=http://127.0.0.1:11434
VISION_INFINIE_MODEL=<modele-local-installe>
```

Ne pas ajouter de clé API pour un serveur Ollama local. Ne jamais exposer le port local publiquement sans authentification, filtrage réseau et revue de sécurité.

## Vérifications obligatoires

1. Confirmer que le binaire Ollama est installé.
2. Confirmer que le service local répond.
3. Lister les modèles réellement installés.
4. Envoyer une requête de test non sensible.
5. Mesurer latence, consommation mémoire et stabilité.
6. Tester timeout, serveur indisponible et réponse malformée.
7. Confirmer que le fallback déterministe fonctionne.
8. Vérifier que les journaux ne contiennent ni secrets ni données privées inutiles.

## Politique de routage initiale

- Local Ollama : prototypage, classification, extraction et tâches compatibles avec les capacités mesurées du modèle.
- Fournisseur distant : uniquement si configuré, autorisé et nécessaire.
- Mode déterministe : fallback en cas d'indisponibilité ou de confiance insuffisante.
- Toute action externe reste soumise au moteur d'approbation, indépendamment du modèle.

## Limite actuelle

La session ChatGPT ne dispose pas d'une connexion directe au service Ollama de l'appareil. La configuration et le test réel doivent être exécutés sur la machine où Ollama est installé.
