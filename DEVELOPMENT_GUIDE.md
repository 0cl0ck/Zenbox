# 🚀 Guide de Développement Zenbox - De l'idée à la production

## 📋 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Phase 0 : Setup et architecture](#phase-0--setup-et-architecture)
3. [Phase 1 : Backend et infrastructure](#phase-1--backend-et-infrastructure)
4. [Phase 2 : Features F1-F4 (MVP Essentiel)](#phase-2--features-f1-f4-mvp-essentiel)
5. [Phase 3 : Intégrations externes](#phase-3--intégrations-externes)
6. [Phase 4 : Testing et conformité](#phase-4--testing-et-conformité)
7. [Phase 5 : Déploiement et monitoring](#phase-5--déploiement-et-monitoring)
8. [Timeline et jalons](#timeline-et-jalons)
9. [Commandes Claude Code essentielles](#commandes-claude-code-essentielles)

## 🎯 Vue d'ensemble

**État actuel** : 15% - Setup initial Next.js terminé  
**Objectif** : MVP Pack Essentiel (F1-F4) pour décembre 2025  
**Budget technique** : 13 900€ (ou 19 500€ Pack Confort)

### Principes directeurs
1. **Architecture first** : Toujours concevoir avant de coder
2. **AI-assisted, not AI-dependent** : Claude Code accélère mais ne remplace pas la réflexion
3. **Test early, test often** : Tests dès le début de chaque feature
4. **Security by design** : Sécurité intégrée, pas ajoutée après

## 🏗️ Phase 0 : Setup et architecture
**Durée** : 3-4 jours | **Priorité** : CRITIQUE

### 0.1 Configuration de l'environnement

```bash
# 1. Créer la structure des environnements
/implement --persona-devops --c7
"Créer configuration multi-environnements avec:
- .env.local (dev)
- .env.staging 
- .env.production
- Variables pour Stripe, Clerk, PostgreSQL, Redis"

# 2. Configurer les secrets GitHub
/implement --persona-devops
"Setup GitHub secrets pour CI/CD avec toutes les variables d'environnement"
```

### 0.2 Architecture du projet

```bash
# 1. Analyser et définir l'architecture
/analyze --persona-architect --seq --think-hard
"Définir architecture DDD pour plateforme e-commerce self-storage avec:
- Bounded contexts clairs
- Separation of concerns
- Scalabilité prévue
- Intégrations multiples"

# 2. Créer la structure de base
/implement --persona-architect --wave-mode
"Créer structure de dossiers DDD:
src/
  domain/       # Entités et logique métier
  application/  # Use cases
  infrastructure/ # Adaptateurs
  presentation/   # UI et API
  shared/        # Code partagé"
```

### 0.3 Types et modèles de domaine

```bash
# Créer les types TypeScript du domaine
/implement --persona-backend --c7
"Créer types TypeScript pour le domaine métier:
- Box (dimensions, prix, disponibilité)
- Customer (profil, KYC)
- Reservation (statut, dates)
- Contract (PDF, signature)
- Payment (Stripe, factures)"
```

## 💾 Phase 1 : Backend et infrastructure
**Durée** : 5-7 jours | **Priorité** : HAUTE

### 1.1 Base de données PostgreSQL

```bash
# 1. Configurer Prisma avec PostgreSQL
/implement --persona-backend --c7
"Setup Prisma avec PostgreSQL:
- Schema multi-tenant
- Relations complexes
- Soft deletes pour RGPD
- Indexes optimisés
- Migrations versionnées"

# 2. Créer les modèles de données
/implement --persona-backend --seq
"Créer schema Prisma pour:
- Boxes avec gestion des stocks
- Customers avec données KYC
- Reservations avec state machine
- Contracts et documents
- Audit trail complet"
```

### 1.2 Configuration Payload CMS

```bash
# 1. Intégrer Payload CMS
/implement --persona-backend --c7 --wave-mode
"Intégrer Payload CMS 3.0 avec:
- Collections pour Boxes, Tarifs, Promotions
- Gestion des médias via Cloudinary
- Webhooks pour synchronisation
- API REST et GraphQL
- Interface admin localisée"

# 2. Créer les collections
/implement --persona-backend
"Créer collections Payload:
- Boxes (dimensions, photos, équipements)
- PricingPlans (tarifs dynamiques)
- Promotions (codes, périodes)
- FAQs et contenus éditoriaux"
```

### 1.3 Architecture API

```bash
# 1. Créer la couche API
/implement --persona-backend --seq
"Créer architecture API Next.js:
- Route handlers typés
- Middleware de validation Zod
- Error handling centralisé
- Rate limiting
- Logging structuré"

# 2. Implémenter les endpoints de base
/implement --persona-backend --c7
"Créer endpoints REST:
- GET /api/boxes (listing avec filtres)
- GET /api/boxes/[id]/availability
- POST /api/reservations
- GET /api/customer/profile
Avec pagination, cache et validation"
```

## 🛒 Phase 2 : Features F1-F4 (MVP Essentiel)
**Durée** : 15-20 jours | **Priorité** : CRITIQUE

### 2.1 F1 : Catalogue et recherche

```bash
# 1. Backend du catalogue
/implement --persona-backend --seq
"Implémenter logique catalogue:
- Filtres multi-critères (taille, prix, étage)
- Disponibilité temps réel avec Redis
- Algorithme de suggestion
- Cache intelligent avec invalidation"

# 2. Frontend du catalogue
/implement --persona-frontend --magic --c7
"Créer interface catalogue:
- Grid responsive de BoxCards
- Filtres dynamiques (shadcn/ui)
- Tri (prix, taille, disponibilité)
- Skeleton loading
- Vue plan 2D interactive"

# 3. Tests du catalogue
/test --persona-qa --play
"Tester catalogue avec:
- 1000 boxes en base
- 50 utilisateurs simultanés
- Filtres complexes
- Performance < 200ms INP"
```

### 2.2 F2 : Tunnel de réservation

```bash
# 1. Architecture du tunnel
/implement --persona-architect --seq
"Concevoir tunnel multi-étapes avec:
- State machine XState
- Persistance côté serveur
- Reprise après interruption
- Validation progressive"

# 2. Implémenter les étapes
/implement --persona-frontend --magic --wave-mode
"Créer tunnel 4 étapes:
1. Sélection box et période
2. Informations client (KYC)
3. Options additionnelles
4. Récapitulatif et CGV
Avec sauvegarde auto et navigation"

# 3. Logique métier
/implement --persona-backend --c7
"Implémenter règles métier:
- Calcul pricing dynamique
- Vérification disponibilité
- Validation KYC
- Génération référence unique"
```

### 2.3 F3 : Paiement Stripe

```bash
# 1. Configuration Stripe
/implement --persona-payment-integration --stripe
"Configurer Stripe avec:
- Produits pour chaque taille de box
- Prix récurrents mensuels
- Customer Portal
- Webhooks sécurisés
- Mode test et production"

# 2. Intégration paiement
/implement --persona-backend --c7 --stripe
"Implémenter paiement sécurisé:
- Stripe Checkout Session
- Gestion SCA/3D Secure
- Webhooks (payment_intent.succeeded)
- Retry logic
- Logs de conformité PCI"

# 3. UI de paiement
/implement --persona-frontend --magic
"Intégrer Stripe Elements:
- Formulaire embedded
- Gestion erreurs localisée
- Loading states
- Confirmation visuelle"
```

### 2.4 F4 : Portail client

```bash
# 1. Authentication Clerk
/implement --persona-backend --c7
"Intégrer Clerk.dev:
- OAuth2 (Google, Apple)
- Email/password avec MFA
- Middleware Next.js
- Webhooks sync users
- Rôles (customer, admin)"

# 2. Dashboard client
/implement --persona-frontend --magic --wave-mode
"Créer portail client avec:
- Vue d'ensemble contrats actifs
- Historique paiements
- Documents (contrats, factures)
- Gestion profil
- Support intégré"

# 3. Espace documents
/implement --persona-backend --c7
"Implémenter gestion documents:
- Génération PDF contrats
- Stockage sécurisé S3
- Téléchargement authentifié
- Versioning documents"
```

## 🔌 Phase 3 : Intégrations externes
**Durée** : 7-10 jours | **Priorité** : HAUTE

### 3.1 Emails transactionnels (F5)

```bash
# 1. Service d'emails
/implement --persona-backend --c7 --seq
"Créer service emails avec:
- Provider Resend/SendGrid
- Templates React Email
- Queue Bull + Redis
- Retry avec backoff
- Tracking ouvertures"

# 2. Templates emails
/implement --persona-frontend --magic
"Créer templates emails:
- Confirmation réservation
- Rappel paiement
- Bienvenue
- Renouvellement
Multilingues et responsive"
```

### 3.2 Signature électronique (F8)

```bash
# 1. Intégration Yousign
/implement --persona-backend --c7
"Intégrer Yousign API v3:
- Création procédures
- Upload documents
- Invitations signataires
- Webhooks statuts
- Archivage légal"

# 2. Workflow signature
/implement --persona-backend --seq
"Créer workflow signature:
- Génération PDF contrat
- Envoi à signature
- Suivi statut
- Notification completion
- Stockage sécurisé"
```

### 3.3 Médias Cloudinary

```bash
# Configuration Cloudinary EU
/implement --persona-backend --c7
"Setup Cloudinary:
- Upload sécurisé
- Transformations à la volée
- CDN optimisé
- Backup automatique
- Tags et metadata"
```

## 🧪 Phase 4 : Testing et conformité
**Durée** : 5-7 jours | **Priorité** : CRITIQUE

### 4.1 Tests unitaires et intégration

```bash
# 1. Tests domaine métier
/test --persona-qa --c7
"Créer tests unitaires pour:
- Calculs pricing
- Règles disponibilité
- State machines
- Validations métier
Coverage > 80%"

# 2. Tests API
/test --persona-backend
"Tests intégration API:
- Tous les endpoints
- Cas d'erreur
- Rate limiting
- Authentication
Avec Supertest"
```

### 4.2 Tests E2E

```bash
# 1. Parcours critiques
/test --persona-qa --play --wave-mode
"Tests E2E Playwright:
- Réservation complète
- Paiement avec 3DS
- Connexion client
- Gestion compte
Multi-navigateurs"

# 2. Tests de charge
/test --persona-performance --play
"Tests performance:
- 100 users simultanés
- Catalogue 1000 boxes
- Monitoring métriques
- Rapport détaillé"
```

### 4.3 Audit sécurité et conformité

```bash
# 1. Audit OWASP
/analyze --persona-security --seq --ultrathink
"Audit sécurité complet:
- OWASP Top 10
- Injections SQL/XSS
- Authentication
- Session management
- Configuration sécurisée"

# 2. Conformité RGPD
/analyze --persona-security --c7
"Vérifier conformité RGPD:
- Consentements
- Droit à l'oubli
- Export données
- Logs d'audit
- Documentation DPO"
```

## 🚀 Phase 5 : Déploiement et monitoring
**Durée** : 3-5 jours | **Priorité** : HAUTE

### 5.1 Configuration CI/CD

```bash
# 1. GitHub Actions
/implement --persona-devops --c7
"Créer pipelines CI/CD:
- Build et tests sur PR
- Déploiement staging auto
- Déploiement prod manuel
- Rollback automatique
- Notifications Slack"

# 2. Configuration Vercel
/implement --persona-deployment-engineer
"Setup Vercel:
- Environnements multiples
- Edge Functions
- Caching stratégies
- Preview deployments
- Monitoring intégré"
```

### 5.2 Monitoring production

```bash
# 1. Datadog APM
/implement --persona-devops --c7
"Configurer Datadog:
- APM Next.js
- Logs centralisés
- Métriques custom
- Dashboards métier
- Alertes critiques"

# 2. Error tracking
/implement --persona-devops
"Setup Sentry:
- Source maps
- User context
- Performance monitoring
- Release tracking
- Alertes équipe"
```

## 📅 Timeline et jalons

### Planning macro

| Phase | Durée | Dates | Livrables |
|-------|-------|-------|-----------|
| Phase 0 | 4j | Semaine 1 | Architecture validée |
| Phase 1 | 7j | Semaines 2-3 | Backend fonctionnel |
| Phase 2 | 20j | Semaines 4-7 | MVP F1-F4 complet |
| Phase 3 | 10j | Semaines 8-9 | Intégrations externes |
| Phase 4 | 7j | Semaine 10 | Tests et conformité |
| Phase 5 | 5j | Semaine 11 | Production ready |
| Buffer | 7j | Semaine 12 | Corrections et polish |

### Jalons critiques

- **J+14** : Backend opérationnel avec auth
- **J+35** : Tunnel de réservation fonctionnel
- **J+49** : Paiements en production
- **J+60** : MVP complet et testé
- **J+70** : Déploiement production

## 🛠️ Commandes Claude Code essentielles

### Commandes quotidiennes

```bash
# Matin : Planification
/task --persona-architect --seq
"Planifier les tâches du jour en fonction des priorités"

# Développement feature
/implement --persona-[backend|frontend] --c7 --wave-mode
"Implémenter [description feature] avec tests"

# Review et amélioration
/improve --persona-refactorer --seq
"Améliorer [module] pour performance et maintenabilité"

# Fin de journée : Tests
/test --persona-qa --play
"Valider les développements du jour"
```

### Commandes spéciales

```bash
# Architecture complexe
/analyze --persona-architect --seq --ultrathink
"Concevoir solution pour [problème complexe]"

# Debug difficile
/troubleshoot --persona-error-detective --seq
"Investiguer [bug description] avec logs et traces"

# Optimisation performance
/improve --persona-performance --play --c7
"Optimiser [feature] pour < 200ms INP"

# Documentation
/document --c7
"Documenter [API|feature|architecture] avec exemples"
```

### Workflow type journée

1. **9h00** : Review tasks + planning
2. **9h30** : Implementation avec tests
3. **12h00** : Commit et push
4. **14h00** : Nouvelle feature ou refactoring
5. **16h30** : Tests E2E et intégration
6. **17h30** : Documentation et clean up

## 🎯 Best practices à respecter

### Code quality

- **Commits atomiques** : Une feature = un commit
- **Tests first** : TDD pour la logique métier
- **Code review** : Même en solo avec Claude Code
- **Documentation** : JSDoc pour les fonctions publiques

### Architecture

- **SOLID principles** : Toujours respectés
- **DRY** : Factoriser le code dupliqué
- **KISS** : Solutions simples d'abord
- **YAGNI** : Pas de sur-ingénierie

### Sécurité

- **Input validation** : Toujours avec Zod
- **SQL injection** : Utiliser Prisma
- **XSS** : Sanitizer les entrées
- **Secrets** : Jamais dans le code

## 💡 Tips pour réussir

1. **Plan before code** : Toujours utiliser --seq ou --think avant d'implémenter
2. **Test continuously** : Lancer les tests après chaque changement
3. **Use the right persona** : Chaque agent a sa spécialité
4. **Document as you go** : Plus facile que de revenir après
5. **Ask for reviews** : Utiliser --persona-code-reviewer régulièrement

## 🚨 Pièges à éviter

- ❌ Coder sans architecture claire
- ❌ Ignorer les tests "pour gagner du temps"
- ❌ Mettre la logique métier dans l'UI
- ❌ Oublier la sécurité jusqu'à la fin
- ❌ Ne pas utiliser les MCP servers

## 📞 Support et ressources

- **Documentation** : `/explain --c7 [topic]`
- **Debug** : `/troubleshoot --seq [issue]`
- **Architecture** : `/analyze --persona-architect`
- **Performance** : `/improve --persona-performance`

---

Ce guide est votre feuille de route. Suivez-le étape par étape, et vous aurez un MVP professionnel et scalable prêt pour décembre 2025. Bonne chance ! 🚀