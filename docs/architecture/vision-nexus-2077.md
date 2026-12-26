# VISION NEXUS 2077 — Architecture fondatrice

**Statut :** proposition d'architecture — branche expérimentale `nexus-2077`  
**Principe :** VISION • PENSÉE • ACTION  
**Horizon :** concevoir aujourd'hui une plateforme évolutive vers les capacités de demain.

## 1. Vision produit

VISION NEXUS est une plateforme d'orchestration qui transforme une demande ou un objectif en mission structurée, en mobilisant des agents spécialisés, des outils autorisés et des preuves vérifiables.

La promesse produit n'est pas « une IA qui fait tout ». C'est un système qui :
1. comprend l'objectif et ses contraintes ;
2. construit un plan explicite ;
3. délègue des tâches limitées à des agents spécialisés ;
4. contrôle les résultats et leur provenance ;
5. demande une validation humaine avant toute action externe sensible ;
6. mesure le résultat obtenu.

L'ambition internationale et l'objectif économique à long terme sont des hypothèses stratégiques, pas des prévisions ni des garanties.

## 2. Principes d'architecture

- **Human-in-the-loop :** aucune publication, dépense, prise de contact, suppression ou modification externe sensible sans approbation explicite.
- **Least privilege :** chaque agent reçoit uniquement les permissions indispensables.
- **Traçabilité :** décisions, appels d'outils, validations et résultats doivent être journalisés.
- **Modularité :** fournisseurs de modèles et outils interchangeables derrière des interfaces.
- **Portabilité :** privilégier les standards ouverts et éviter le verrouillage fournisseur.
- **Privacy by design :** minimiser les données personnelles, séparer secrets et code, définir rétention et accès.
- **Evidence-first :** distinguer faits sourcés, hypothèses, propositions et actions confirmées.
- **Fail-safe :** en cas d'incertitude, d'erreur ou de dépassement de permission, suspendre et demander une validation.

## 3. Architecture logique

```mermaid
flowchart TD
    U[Utilisateur / Interface] --> G[API Gateway & Identity]
    G --> D[MASTER AI / Central Director]
    D --> P[Mission Planner]
    P --> R[Research Agent]
    P --> B[Builder Agent]
    P --> Q[Quality Agent]
    R --> T[Tool Gateway]
    B --> T
    Q --> E[Evidence & Evaluation]
    T --> A[Approval Gate]
    A --> X[Connecteurs autorisés]
    D --> M[(Mission Store)]
    E --> M
    A --> L[(Audit Log)]
    D --> O[Model Router]
    O --> LM[Local Models]
    O --> CM[Cloud Models - optional]
```

Ce diagramme décrit une cible logique. Il ne signifie pas que tous ces services sont déjà implémentés ou déployés.

## 4. Composants

| Composant | Responsabilité |
|---|---|
| MASTER AI / Central Director | Point de coordination, état de mission, synthèse |
| Mission Planner | Décomposition en tâches, dépendances et critères d'acceptation |
| Research Agent | Recherche et collecte en lecture seule, citations et provenance |
| Builder Agent | Production dans un espace de travail isolé, sans publication autonome |
| Quality Agent | Vérification, tests, cohérence et détection des lacunes |
| Model Router | Sélection d'un modèle selon coût, latence, confidentialité et qualité |
| Tool Gateway | Interface contrôlée vers les outils et connecteurs |
| Approval Gate | Validation explicite des actions sensibles |
| Evidence Store | Sources, résultats, pièces justificatives et évaluations |
| Audit Log | Historique append-only des événements et décisions |

## 5. Cycle d'une mission

1. **Intake** — recevoir l'objectif, le contexte et les limites.
2. **Clarification** — identifier les informations manquantes essentielles.
3. **Planification** — produire tâches, dépendances, risques et critères d'acceptation.
4. **Exécution contrôlée** — agents spécialisés dans leurs permissions.
5. **Vérification** — contrôle des sources, tests et résultats.
6. **Approbation** — présenter les actions externes et attendre le consentement explicite.
7. **Exécution autorisée** — appeler uniquement les connecteurs approuvés.
8. **Clôture** — rapport, preuves, métriques et leçons.

## 6. Modèle de données minimal

- `Mission` : identifiant, objectif, propriétaire, statut, dates, niveau de risque.
- `Task` : mission, agent, entrées, dépendances, statut, critères d'acceptation.
- `Artifact` : fichier ou résultat, version, provenance, empreinte.
- `Evidence` : source, date de collecte, extrait utile, fiabilité, lien vers tâche.
- `Approval` : action proposée, portée, demandeur, décision, horodatage.
- `AuditEvent` : acteur, action, cible, résultat, horodatage, corrélation.

Les secrets et données personnelles ne doivent pas être placés dans les dépôts Git ou les journaux en clair.

## 7. Sécurité et limites

- Authentification et autorisation côté serveur avant toute exposition multi-utilisateur.
- Isolation des tâches et validation des fichiers entrants.
- Gestion des secrets via variables d'environnement ou coffre dédié.
- Limites de débit, quotas, délais d'attente et budgets configurables.
- Protection contre prompt injection et instructions non fiables provenant de documents ou sites.
- Tests de permissions et tests de non-régression.
- Sauvegardes, observabilité, réponse aux incidents et revue de confidentialité avant production.

## 8. Stratégie de réalisation

La base existante `VISION-INFINIE.` est conservée. Cette branche ajoute une couche de conception et ne remplace pas l'architecture fonctionnelle existante. Les évolutions du code devront être incrémentales, testées et réversibles.

## 9. Critères de réussite du premier prototype

- Une mission peut être créée, planifiée et suivie.
- Les agents ne dépassent pas leurs permissions.
- Les résultats sont vérifiables et accompagnés de preuves.
- Toute action externe sensible est bloquée jusqu'à approbation explicite.
- Les erreurs sont visibles et auditables.
- Un scénario complet peut être exécuté localement sans dépense d'API payante.
