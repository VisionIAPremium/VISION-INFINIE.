# VISION NEXUS 2077 — Permissions des agents

## Règle générale

Un agent propose et produit dans son périmètre. Il ne s'accorde jamais lui-même de nouvelles permissions. Toute action externe sensible requiert une approbation explicite de l'utilisateur autorisé.

## Matrice initiale

| Rôle | Permissions autorisées | Interdictions par défaut |
|---|---|---|
| MASTER AI / Director | Lire l'état de mission, planifier, déléguer, synthétiser | Exécuter seul une action externe sensible |
| Research Agent | Recherche en lecture seule, collecte de sources, synthèse | Écrire dans des comptes externes, contacter des tiers |
| Builder Agent | Créer ou modifier des artefacts dans un espace isolé | Publier, déployer, modifier la production |
| Quality Agent | Lire les artefacts et tests, vérifier les critères | Modifier les résultats pour masquer un échec |
| Tool Gateway | Exposer uniquement les outils explicitement autorisés | Accepter une permission implicite ou globale |
| Approval Gate | Vérifier une approbation explicite et sa portée | Déduire le consentement du silence ou d'une ancienne approbation |

## Actions exigeant une approbation distincte

- Envoi de messages ou d'e-mails.
- Publication de contenu ou de code.
- Déploiement et changement de production.
- Dépenses, achats, abonnements et appels payants.
- Suppression ou modification de données externes.
- Partage de données personnelles ou confidentielles.
- Création de comptes ou modification des accès.

## Exigences de validation

Une approbation doit préciser :
- l'action exacte ;
- la cible et le compte concernés ;
- les données qui seront transmises ;
- les conséquences et coûts éventuels ;
- la durée ou le caractère ponctuel de l'autorisation.

Une approbation ne s'étend pas à une action différente. Toute ambiguïté suspend l'exécution.

## Audit

Chaque proposition, décision, approbation, refus et résultat doit être journalisé avec un identifiant de corrélation. Les secrets ne doivent jamais être journalisés en clair.

## État de cette politique

Cette matrice est une politique cible pour le développement. Elle ne prétend pas que tous les contrôles techniques sont déjà implémentés dans le dépôt. Leur présence doit être vérifiée par audit et tests avant tout usage multi-utilisateur ou en production.
