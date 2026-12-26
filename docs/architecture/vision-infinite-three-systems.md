# VISION INFINIE — Architecture opérationnelle des trois systèmes

**Statut :** spécification initiale, branche expérimentale `nexus-2077`  
**Principe :** VISION • PENSÉE • ACTION  
**Doctrine :** 100 % IA / 100 % no-code / 100 % humain — trois objectifs fonctionnels indépendants, non une répartition de ressources.

## Objectif

Construire un portefeuille cohérent d'actifs logiciels réutilisables, chacun rattaché à un problème réel, à des utilisateurs identifiés, à une proposition de valeur mesurable et à un propriétaire responsable. La création de plusieurs actifs ne garantit ni revenus ni valorisation : chaque actif doit passer une validation produit et opérationnelle.

## Système 1 — MASTER AI

**Mission :** orchestrer les missions, modèles et agents.

Modules :
- Mission Intake : reçoit objectif, contexte, contraintes et critères de réussite.
- Mission Planner : décompose les objectifs en tâches, dépendances et livrables.
- Model Router : choisit un fournisseur selon qualité, coût, latence, confidentialité et disponibilité.
- Agent Registry : décrit mission, permissions, outils, propriétaire et limites de chaque agent.
- Tool Gateway : contrôle les appels aux services externes.
- Memory & Context : conserve uniquement le contexte autorisé, avec durée de rétention.
- Evaluation Core : vérifie preuves, critères d'acceptation, tests et régressions.
- Error Guardian : détecte, classe, bloque, explique et propose une correction ; toute réparation ayant un effet externe reste soumise à autorisation.
- Governance Core : permissions minimales, journal d'audit et approbation humaine.

**Statut de départ :** s'appuie sur le moteur Python existant de `VISION-INFINIE.`. Ne pas prétendre que l'orchestration distribuée ou les agents autonomes sont déjà en production.

## Système 2 — NEXUS FLOW

**Mission :** résoudre un processus métier précis de bout en bout.

Premier cas d'usage :
1. réception d'une demande client ;
2. classification et extraction des informations ;
3. préparation d'une réponse ou d'un devis ;
4. création et affectation des tâches ;
5. suivi du statut et des délais ;
6. validation humaine avant envoi ou engagement ;
7. mesure du délai de traitement, du taux de résolution et de la satisfaction.

Le premier pilote doit cibler un seul segment de petites entreprises et un seul processus répétitif. Le segment sera choisi après entretiens et observation de tâches réelles.

## Système 3 — ASSET OS

**Mission :** piloter le portefeuille d'actifs numériques.

Chaque actif possède :
- identifiant et nom ;
- problème résolu et utilisateurs cibles ;
- proposition de valeur ;
- modèle économique hypothétique ;
- étape du cycle de vie ;
- responsable ;
- coûts réels et revenus réels, séparés des projections ;
- utilisateurs actifs et rétention lorsque mesurables ;
- preuves, liens, risques et prochaine action.

Cycle de vie : `IDEA` → `DISCOVERY` → `PROTOTYPE` → `PILOT` → `VALIDATED` → `GROWING` → `MAINTENANCE` ou `RETIRED`.

Un actif n'est déclaré validé qu'après usage réel et critères préétablis. Les revenus, marges et valorisations ne sont jamais inventés.

## Répartition des plateformes

| Plateforme | Responsabilité | Règle |
|---|---|---|
| GitHub — `VISION-INFINIE.` | Moteur Python, API, tests, contrats d'agents, documentation technique | Code versionné, branches isolées, tests avant fusion |
| Supabase — projet existant | PostgreSQL, Auth, RLS, stockage et fonctions serveur | Réutiliser le projet existant ; aucune clé secrète côté client ; RLS sur toutes les tables exposées |
| Lovable — projet existant non publié | Interface web responsive pour MASTER AI / ASSET OS | Ne pas créer de doublon ; vérifier crédits et changements avant publication |
| Bubble — `vision-ia-premium-os` | Console opérationnelle no-code et suivi des systèmes | Version test uniquement ; pas de publication sans validation |

## Contrats de sécurité

- Toute action externe sensible doit avoir une approbation explicite, liée à une action, une cible et une portée précises.
- Les agents ne peuvent pas augmenter leurs propres permissions.
- Les secrets ne sont jamais stockés dans le code, le navigateur, Airtable public ou les journaux.
- Les politiques RLS doivent être testées avec utilisateurs autorisés et non autorisés.
- Les sorties de modèles sont des propositions tant qu'elles ne sont pas vérifiées.
- Les erreurs critiques bloquent le flux ; elles ne sont jamais compensées par une moyenne de score.
- Les données de démonstration sont clairement marquées et séparées des données réelles.

## Indicateurs du pilote

- temps médian de traitement ;
- taux de tâches terminées avec preuve ;
- taux d'erreurs critiques ;
- taux de reprise humaine ;
- coût par tâche réussie ;
- utilisateurs actifs et rétention ;
- revenu réellement encaissé, seulement si le produit est légalement et opérationnellement prêt.

## Ordre de réalisation

1. Créer la console Bubble de suivi et le registre d'actifs.
2. Finaliser les contrats d'API et les tests du moteur Python.
3. Débloquer l'accès Supabase, inspecter schéma et RLS, puis préparer une migration réversible.
4. Mettre à jour l'interface Lovable existante sans créer de projet supplémentaire.
5. Connecter un flux NEXUS FLOW de démonstration avec données fictives.
6. Tester les permissions, erreurs, reprises et preuves.
7. Lancer un pilote contrôlé après validation humaine.

## État et limites

Ce document est une spécification. Il ne prouve pas qu'une intégration, une base de données, un déploiement, une vente ou une automatisation est déjà opérationnel. Chaque mise en service doit être vérifiée séparément.
