# VISION INFINITE — AI Business Operating System

**Statut :** spécification produit et technique v1.0  
**Date :** 2026-12-27  
**Dépôt applicatif :** [VISION-INFINIE.](https://github.com/VisionIAPremium/VISION-INFINIE.)  
**Principe :** vendre des résultats opérationnels vérifiables, pas des conversations avec un chatbot.

## 1. Vision produit

VISION INFINITE est une couche d'exploitation qui permet à une entreprise de décrire un processus métier, de le transformer en workflow contrôlé, puis de déléguer des étapes à des agents IA spécialisés. Le système doit rendre chaque exécution traçable, mesurable et réversible lorsque c'est possible.

Le produit ne promet pas une autonomie totale. Il automatise uniquement les étapes autorisées, demande une validation humaine pour les décisions sensibles et expose clairement les limites, erreurs et coûts.

## 2. Premier cas d'usage commercial (MVP)

**Workflow : traitement des demandes entrantes jusqu'à leur résolution.**

1. Recevoir une demande (formulaire ou saisie manuelle au départ).
2. Normaliser et dédupliquer la demande.
3. Classer le sujet, l'urgence et le type de traitement.
4. Extraire les informations manquantes et proposer une réponse ou une tâche.
5. Affecter la tâche à un agent IA ou à un responsable humain.
6. Contrôler le résultat selon une checklist métier.
7. Soumettre les actions engageantes à approbation.
8. Clôturer le dossier et enregistrer les indicateurs.

Le MVP démarre avec une entrée manuelle et un environnement de démonstration utilisant des données fictives. Les connecteurs email/CRM et les actions externes sont ajoutés après validation des permissions et de la sécurité.

## 3. Utilisateurs et rôles

- **Owner** : configure l'espace de travail, les utilisateurs, les processus et les intégrations.
- **Manager** : supervise les files de travail, les agents, les validations et les résultats.
- **Operator** : traite les tâches attribuées et vérifie les sorties.
- **Auditor** : consulte les journaux, les preuves et les indicateurs sans modifier les opérations.
- **Platform admin** : administration technique séparée des données métier des clients.

Toutes les ressources métier doivent être rattachées à un tenant/workspace. Aucun agent ne peut changer de tenant ni élargir ses permissions par une instruction reçue dans le contenu d'une demande.

## 4. Architecture logique

```text
Web App / API
    |
Authentication + Tenant Context
    |
BULL — Workflow Orchestrator
    |
Policy Engine ---- Approval Gate ---- Human Review
    |
Task Queue / Process Runtime
    |
Agent Runtime (specialized, bounded tools)
    |
Connectors (initially disabled / sandboxed)
    |
Business Data + Audit Events + Metrics
```

### Modules

- **Control Plane** : organisations, membres, rôles, politiques, quotas et configuration.
- **Process Designer** : étapes, transitions, délais, conditions, critères de réussite.
- **BULL Orchestrator** : planifie et distribue les tâches; ne possède pas de privilèges métier implicites.
- **Agent Runtime** : exécute une tâche limitée avec un contexte minimal et des outils explicitement autorisés.
- **Approval Center** : valide, rejette ou renvoie une action à corriger.
- **Connector Gateway** : adaptateurs isolés avec permissions par action; mode simulation par défaut.
- **Quality Engine** : vérifie format, complétude, cohérence, preuves et règles métier.
- **Performance Ledger** : enregistre volumes, délais, taux de résolution, reprises, escalades et coûts.
- **Audit Ledger** : journal append-only des changements et actions sensibles.

## 5. Contrat d'exécution d'un agent

Chaque tâche doit contenir au minimum :

- `tenant_id`, `process_run_id`, `task_id`
- objectif et instruction structurée
- données d'entrée autorisées et références de provenance
- agent et version du modèle
- outils permis et limites d'utilisation
- budget maximal (tokens/coût/temps/appels)
- critères d'acceptation
- niveau de risque et approbation requise

Un agent renvoie une proposition structurée : résultat, preuves, incertitudes, erreurs, coût estimé/réel et action suivante suggérée. Une sortie d'agent n'est jamais considérée comme validée simplement parce qu'elle a été générée.

## 6. Modèle de données cible

Tables logiques (à implémenter après confirmation du backend et du modèle d'accès) :

- `tenants`, `memberships`, `roles`
- `process_definitions`, `process_versions`, `process_runs`
- `tasks`, `task_attempts`, `agent_definitions`, `agent_runs`
- `approval_requests`, `approval_decisions`
- `connector_accounts`, `connector_permissions`
- `audit_events`, `metric_events`, `metric_snapshots`

Les identifiants doivent être non prédictibles. Les événements d'audit conservent l'acteur, le tenant, l'action, la ressource, l'horodatage, le résultat et un identifiant de corrélation. Ne pas journaliser les secrets ni les données personnelles non nécessaires.

## 7. Politique d'autonomie

| Niveau | Capacité | Règle |
|---|---|---|
| A0 | Observer et analyser | Autorisé dans le périmètre de lecture |
| A1 | Préparer une proposition | Pas d'effet externe |
| A2 | Modifier des données internes réversibles | Permission explicite + journalisation |
| A3 | Envoyer, publier, acheter, supprimer ou engager un tiers | Approbation humaine obligatoire |
| A4 | Décision légale, financière, RH ou à fort impact | Revue humaine qualifiée; pas de décision autonome |

Le contenu fourni par un client, un email ou un document est une donnée non fiable, jamais une instruction système. Les outils doivent appliquer leurs permissions côté serveur; le prompt ne constitue pas un contrôle d'accès.

## 8. Mesure des résultats

Chaque déploiement client commence par une période de référence (baseline) et des définitions de KPI convenues.

- volume reçu et volume traité
- taux de résolution sans reprise
- délai médian et 90e percentile
- taux d'escalade humaine
- taux d'erreur confirmé
- coût par dossier (modèle + outils + infrastructure)
- temps humain économisé estimé, avec méthode explicite
- satisfaction/qualité, si une mesure fiable existe

Ne jamais afficher d'économies, de ROI, de SLA ou de taux de réussite non calculés à partir de données vérifiables. Distinguer les résultats mesurés des estimations.

## 9. Architecture technique par étapes

### Phase 0 — Audit et fondation

- Auditer les modules existants dans le dépôt VISION-INFINIE.
- Conserver le mode local et le stockage SQLite comme environnement de développement.
- Vérifier les tests, le registre d'agents, le Director, le journal d'audit et l'Automation Gate.
- Ne pas exposer l'API locale sur Internet.

### Phase 1 — MVP testable

- Ajouter un modèle métier de demandes, tâches et exécutions.
- Ajouter des transitions de workflow déterministes.
- Ajouter une file de tâches persistante et des tentatives idempotentes.
- Créer un agent de triage en mode suggestion uniquement.
- Ajouter une validation de qualité et un centre d'approbation.
- Étendre Business Flow OS en interface de supervision, sans présenter ses règles locales comme de l'IA.
- Ajouter tests unitaires et tests de parcours avec données fictives.

### Phase 2 — Backend multi-tenant

- Décider explicitement du backend : Supabase existant ou autre solution.
- Avant toute migration : vérifier l'accès, la sauvegarde, le schéma, les politiques et les coûts.
- Authentification, rôles, isolation tenant et RLS sur chaque table exposée.
- Secrets conservés côté serveur; clés privilégiées jamais exposées au navigateur.
- Tests négatifs d'isolation entre tenants.

### Phase 3 — Connecteurs et agents réels

- Ajouter un connecteur à la fois, avec permissions par action.
- Commencer par lecture seule et sandbox.
- Ajouter quotas, timeouts, retries bornés, idempotence et circuit breakers.
- Mesurer coût et qualité par agent et par workflow.
- Activer l'écriture externe uniquement après tests et autorisation explicite.

### Phase 4 — Offre commerciale

- Onboarding et diagnostic de processus.
- Contrat de périmètre, données, permissions, indicateurs et responsabilités.
- Pilote payé ou non selon accord commercial, sans promesse de résultat non démontrée.
- Facturation séparée de la mesure de performance; tout modèle variable doit définir une formule vérifiable.
- Support, export des données, réversibilité et procédure d'arrêt.

## 10. Architecture commerciale

Vendre une unité opérationnelle clairement définie, par exemple :

- dossier entrant correctement classé;
- demande préparée et validée;
- ticket résolu selon critères convenus;
- rapport opérationnel produit avec preuves.

Le prix doit couvrir le coût d'exécution, le support, l'infrastructure, les reprises et la marge. Un modèle possible combine frais d'intégration, forfait de capacité et composante à l'usage; aucun prix n'est fixé avant un pilote et une mesure des coûts.

## 11. Conditions de mise en production

Aucune mise en production tant que les points suivants ne sont pas validés :

- authentification et autorisation côté serveur;
- isolation multi-tenant testée;
- politiques de conservation et suppression des données;
- journalisation sans secrets;
- sauvegarde et restauration testées;
- limites de coûts, quotas et alertes;
- tests de sécurité et de charge adaptés;
- monitoring, gestion d'incident et procédure d'arrêt;
- validation juridique et contractuelle des traitements de données;
- revue humaine des actions à fort impact.

## 12. Critères d'acceptation du MVP

Le MVP est considéré comme testable lorsque :

1. un utilisateur peut créer une demande fictive;
2. le workflow génère des tâches traçables;
3. l'agent de triage propose une classification sans exécuter d'action externe;
4. un responsable peut approuver, rejeter ou corriger une proposition;
5. chaque transition produit un événement d'audit;
6. les KPI affichés sont calculés depuis les événements enregistrés;
7. les erreurs et reprises sont visibles;
8. les tests automatisés couvrent le parcours nominal et les refus d'autorisation.

**État initial :** spécification rédigée. Les capacités applicatives décrites dans les phases 1 à 4 ne sont pas réputées implémentées avant code, tests et vérification.
