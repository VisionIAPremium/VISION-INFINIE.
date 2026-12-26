# VISION INFINIE — Architecture des trois systèmes

**Statut :** spécification initiale sur la branche `nexus-2077`. Ce document ne signifie pas que les services externes sont déployés.

## Objectif

Construire une plateforme modulaire qui transforme des missions en résultats vérifiables. La plateforme suit la doctrine fonctionnelle 100/100/100 : exploiter l'IA là où elle apporte de la valeur, utiliser le no-code là où il est adapté, et réserver les décisions sensibles à une responsabilité humaine explicite.

## Les trois actifs logiciels

### 1. MASTER AI — intelligence et orchestration
- Reçoit les objectifs et les transforme en missions structurées.
- Décompose chaque mission en tâches, choisit les agents et propose un modèle.
- Consulte les sources autorisées et conserve la provenance des éléments.
- Évalue les résultats et détecte les erreurs.
- Prépare les actions externes pour validation humaine.
- N'exécute jamais une action sensible sans autorisation traçable.

### 2. NEXUS FLOW — opérations et processus
- Centralise les demandes, dossiers, clients, tâches et échéances.
- Transforme une demande en workflow avec responsable, statut et résultat attendu.
- Prépare les réponses, synthèses et propositions commerciales.
- Suit les délais, la qualité, les blocages et le coût de traitement.
- Démarre en mode supervision : aucune communication client ni transaction sans approbation.

### 3. ASSET OS — portefeuille d'actifs numériques
- Répertorie produits, applications, APIs, contenus, automatisations et partenariats.
- Suit le propriétaire, le statut, les dépendances, les coûts et les indicateurs.
- Distingue prototype, pilote validé, produit exploité et actif arrêté.
- Mesure usage, rétention, revenus réellement encaissés, marge et coût de support.
- Priorise les actifs selon preuves d'utilité, risque et capacité d'exécution.

## Architecture technique cible

| Couche | Responsabilité | Technologie cible |
|---|---|---|
| Intelligence | orchestration, agents, routage de modèles | Python, VISION-INFINIE |
| Modèles | modèle local et fournisseurs interchangeables | Ollama local, adaptateur OpenAI-compatible |
| Données | comptes, organisations, missions, tâches, preuves | Supabase / PostgreSQL |
| Interface | cockpit et vues métiers | Lovable |
| Opérations no-code | formulaires, workflows et interfaces complémentaires | Bubble |
| Automatisation | événements et intégrations autorisés | Make / n8n |
| Versionnement | code, tests, revue et historique | GitHub |

## Contrats de données communs

- `Mission`: id, organization_id, objective, mode, status, priority, created_by, created_at.
- `Task`: id, mission_id, agent_id, title, status, input_ref, output_ref, due_at.
- `Artifact`: id, mission_id, task_id, type, storage_ref, checksum, created_at.
- `Evidence`: id, artifact_id, source_uri, excerpt, observed_at, confidence, verifier.
- `Approval`: id, action_type, payload_hash, requested_by, approved_by, status, expires_at.
- `AuditEvent`: id, organization_id, actor, action, resource_type, resource_id, timestamp, outcome.

Chaque objet métier est rattaché à une organisation. L'isolation multi-tenant doit être imposée par authentification et politiques RLS, pas par un simple filtre d'interface.

## Cycle d'exécution

1. Recevoir l'objectif.
2. Vérifier l'identité, le périmètre et les autorisations.
3. Décomposer la mission.
4. Choisir les agents et modèles disponibles.
5. Exécuter uniquement les tâches autorisées.
6. Collecter les artefacts et leurs preuves.
7. Exécuter les contrôles qualité et sécurité.
8. Bloquer les actions externes en attente d'approbation.
9. Produire un rapport de résultat.
10. Vérifier l'effet réel après toute action autorisée.

## Error Guardian

- Détecter erreurs de schéma, données manquantes, réponses invalides, délais dépassés et régressions.
- Classer par gravité et impact.
- Bloquer les actions dangereuses ou incohérentes.
- Proposer une cause probable et une correction limitée.
- Exécuter les corrections automatiques uniquement dans un environnement isolé et réversible.
- Exiger une validation humaine pour les changements de production, suppressions, dépenses, publication, accès et messages externes.
- Ajouter un test de non-régression et vérifier le résultat.

## Indicateurs de pilotage

- taux de missions terminées avec preuves ;
- taux d'erreurs critiques ;
- taux de reprise et temps de résolution ;
- coût par mission terminée ;
- temps économisé vérifié ;
- utilisateurs actifs et rétention ;
- conversion et revenus réellement encaissés ;
- marge brute et coûts de support.

Aucun score global ne remplace les critères critiques. Les statuts sont : VALIDÉ, VALIDÉ SOUS CONDITIONS, À AMÉLIORER, REFUSÉ POUR CET USAGE.

## Ordre de construction

1. Stabiliser les contrats Mission / Task / Artifact / Evidence.
2. Implémenter le premier cycle local dans VISION-INFINIE.
3. Tester le fournisseur Ollama et le mode de secours.
4. Définir les migrations Supabase et les politiques RLS avant toute exposition.
5. Relier une interface Lovable existante au backend après restauration de ses crédits.
6. Construire le cockpit Bubble dans la version de développement.
7. Valider un seul cas d'usage NEXUS FLOW avec des utilisateurs pilotes.

## Limites de cette étape

- Aucun déploiement, publication, paiement ou appel payant.
- Aucun secret ni jeton dans Git.
- Aucune migration Supabase appliquée tant que la connexion SQL n'est pas fonctionnelle et que le schéma existant n'est pas audité.
- Aucune affirmation de fonctionnement local Ollama avant test réel.
