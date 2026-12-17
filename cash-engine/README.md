# KEITA SOLUTION — AI Cash Engine V0.1

Cockpit front-end de démonstration pour organiser les demandes clients, préparer des propositions et suivre des indicateurs de gestion.

## Ouvrir
Ouvrir `index.html` dans un navigateur moderne. Aucun build ni dépendance externe n'est requis.

## Fonctions incluses
- Tableau de bord avec demandes, propositions, valeur potentielle et revenus saisis.
- Registre local de demandes clients.
- Générateur de brouillons de propositions à relire.
- Catalogue initial de services IA/no-code.
- Journal manuel de revenus confirmés.
- Export JSON des données locales.
- Interface responsive en français.

## Limites et sécurité
- Prototype front-end uniquement : les données restent dans le `localStorage` du navigateur utilisé.
- Aucune authentification, base distante, sauvegarde serveur, IA connectée, automatisation Make/n8n ou paiement en ligne.
- Le générateur de proposition est un modèle déterministe local, pas un modèle d'IA.
- Les revenus doivent être saisis manuellement après vérification. Le tableau n'est ni une comptabilité ni un outil fiscal.
- Aucune déclaration commerciale, facturation, collecte de paiement ou communication client n'est exécutée.
- Ne pas saisir de données personnelles sensibles, secrets, données bancaires ou informations confidentielles.
- Avant un usage réel : cadrer l'activité et le statut légal, sécuriser les données, définir les contrats/conditions, faire valider les obligations fiscales et comptables, puis mettre en place une authentification et un backend.

## Architecture cible, non connectée dans cette version
1. Interface : Vercel ou hébergement statique.
2. Backend et données : API sécurisée + base de données avec contrôle d'accès.
3. IA : fournisseur via clé conservée côté serveur uniquement.
4. Automatisation : webhooks Make/n8n après validation humaine.
5. Paiements : prestataire agréé uniquement après vérifications juridiques et tests.

## Test manuel rapide
1. Ouvrir l'onglet « Demandes clients » et ajouter une demande fictive.
2. Ouvrir « Propositions », sélectionner la demande et générer un brouillon.
3. Enregistrer le brouillon et vérifier les indicateurs.
4. Dans « Indicateurs », ajouter un revenu fictif clairement identifié comme test, puis exporter les données.
5. Ne pas utiliser de données ou de paiements réels dans cette version.
