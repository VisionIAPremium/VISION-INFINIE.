# Supabase — modèle de données V1 proposé

**Statut :** proposition documentaire uniquement. Aucune table ni politique n'a été créée.

## Modèle initial

- organizations: organisations et espaces de travail.
- organization_members: association utilisateur / organisation / rôle.
- missions: objectifs et état d'exécution.
- tasks: unités de travail rattachées à une mission.
- artifacts: fichiers et résultats produits.
- evidence: références et preuves associées aux résultats.
- approvals: autorisations ponctuelles, expirables et liées à un contenu haché.
- audit_events: journal append-only des opérations.
- assets: inventaire des applications, produits, automatisations et services.
- asset_metrics: mesures datées et sourcées des actifs.

## Sécurité obligatoire

- Activer RLS sur toutes les tables exposées.
- Chaque ligne métier porte un organization_id.
- L'accès dépend d'une appartenance vérifiée à l'organisation et d'un rôle stocké côté serveur.
- Ne jamais utiliser user_metadata modifiable par l'utilisateur pour autoriser une opération.
- Les mises à jour doivent vérifier l'appartenance dans USING et WITH CHECK.
- Aucune clé service_role ou clé secrète dans le frontend.
- Les vues exposées doivent utiliser security_invoker quand compatible.
- Les événements d'audit ne sont pas modifiables par les utilisateurs ordinaires.
- Aucun accès public anonyme aux données métier.

## Ordre de migration

1. Auditer les tables, extensions, fonctions, triggers, policies et migrations existants.
2. Confirmer le modèle d'authentification et les rôles.
3. Définir les contraintes, index et clés étrangères.
4. Ajouter les tables sans supprimer ni renommer les objets existants.
5. Activer RLS et ajouter les politiques spécifiques.
6. Tester avec deux organisations et plusieurs rôles.
7. Vérifier les accès anonymes, les accès croisés et les tentatives de réaffectation d'organisation.
8. Lancer les contrôles sécurité/performance et consigner les résultats.

## Blocage technique constaté

La connexion SQL Supabase utilisée par les outils a retourné une erreur d'authentification PostgreSQL. Le projet est signalé actif par la liste des projets, mais les tables et migrations n'ont pas pu être lues. Ne pas appliquer ce modèle tant que l'accès n'est pas réparé et que le schéma réel n'est pas connu.
