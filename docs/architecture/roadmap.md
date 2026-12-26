# VISION NEXUS 2077 — Feuille de route

**Statut :** plan de travail initial, à réviser selon les résultats des tests.

## Phase 0 — Comprendre et sécuriser la base

- [ ] Cartographier les modules existants de `VISION-INFINIE.`.
- [ ] Identifier les interfaces, tests et limites actuelles.
- [ ] Confirmer les chemins d'exécution et les contrôles d'approbation.
- [ ] Établir un état de référence des tests.
- [ ] Documenter les risques et les décisions d'architecture.

**Sortie attendue :** audit technique reproductible, sans régression.

## Phase 1 — Prototype local de mission

- [ ] Formaliser le schéma Mission / Task / Artifact / Evidence.
- [ ] Relier le Central Director au cycle de mission.
- [ ] Définir les contrats Research, Builder et Quality.
- [ ] Ajouter des tests de permissions et d'échec sécurisé.
- [ ] Produire un rapport de mission vérifiable.

**Sortie attendue :** une mission locale de bout en bout, sans action externe.

## Phase 2 — Modèles interchangeables

- [ ] Tester un modèle local via Ollama.
- [ ] Mesurer qualité, latence, mémoire et consommation.
- [ ] Ajouter une politique de routage documentée.
- [ ] Vérifier les licences exactes de chaque modèle et variante.
- [ ] Conserver un mode déterministe de secours.

**Sortie attendue :** fournisseur local interchangeable et évalué.

## Phase 3 — Orchestration visuelle et outils

- [ ] Prototyper des flux visuels avec un outil compatible.
- [ ] Exposer les outils par une passerelle avec permissions explicites.
- [ ] Ajouter des environnements de test isolés.
- [ ] Tester les erreurs, reprises, limites de débit et journaux.

**Sortie attendue :** workflows reproductibles et auditables.

## Phase 4 — Produit pilote

- [ ] Choisir un seul cas d'usage et un segment utilisateur précis.
- [ ] Interroger des utilisateurs potentiels et mesurer le problème réel.
- [ ] Définir une métrique de valeur et des critères de qualité.
- [ ] Tester rétention, coût de service et support.
- [ ] Obtenir une validation juridique, sécurité et confidentialité avant tout pilote réel.

**Sortie attendue :** preuve d'utilité, pas seulement une démonstration technique.

## Phase 5 — Industrialisation conditionnelle

- [ ] Authentification, rôles, isolation multi-tenant.
- [ ] Observabilité, sauvegardes, reprise et réponse aux incidents.
- [ ] Tests de charge et revue de sécurité indépendante.
- [ ] Politique de données, suppression, rétention et export.
- [ ] Contrôle des coûts et limites par compte.
- [ ] Déploiement progressif uniquement après autorisation dédiée.

**Sortie attendue :** service exploitable avec garanties mesurées.

## Règles de passage entre phases

Une phase ne passe à la suivante que si ses critères d'acceptation sont démontrés. L'objectif de chiffre d'affaires ambitieux ne remplace pas la validation du besoin, de la distribution, de la marge, de la fiabilité et de la conformité.

## Hors périmètre de cette branche initiale

- Aucun déploiement.
- Aucun achat ou abonnement.
- Aucun appel à une API payante.
- Aucune publication ou action externe automatisée.
- Aucune modification de la branche `main`.
