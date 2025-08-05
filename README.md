# 🏢 Zenbox - Plateforme de Self-Storage 100% Automatisée

## 📋 À propos

Zenbox est une plateforme de réservation et de gestion de boxes de stockage entièrement automatisée pour un entrepôt de 700m² prévu pour janvier 2026.

## 🚀 Stack Technique

- **Frontend**: Next.js 15, TypeScript, Tailwind CSS, shadcn/ui
- **Backend**: Next.js API Routes, Prisma, PostgreSQL
- **CMS**: Payload CMS 3.0
- **Auth**: Clerk.dev
- **Paiements**: Stripe
- **Email**: Resend/SendGrid
- **Signature**: Yousign
- **Monitoring**: Datadog, Sentry
- **Déploiement**: Vercel

## 📦 Installation

```bash
# Cloner le repository
git clone https://github.com/[votre-username]/zenbox.git
cd zenbox

# Installer les dépendances
cd zenbox-app
npm install

# Configurer les variables d'environnement
cp .env.example .env.local
# Éditer .env.local avec vos clés API

# Lancer le développement
npm run dev
```

## 🏗️ Structure du Projet

```
zenbox/
├── zenbox-app/          # Application Next.js
│   ├── src/
│   │   ├── app/        # App Router Next.js 15
│   │   ├── components/ # Composants UI
│   │   ├── domain/     # Logique métier (DDD)
│   │   ├── infrastructure/ # Services externes
│   │   └── lib/        # Utilitaires
│   ├── prisma/         # Schéma et migrations
│   └── tests/          # Tests unitaires et E2E
├── cdc.md              # Cahier des charges
├── CLAUDE.md           # Guide pour Claude Code
└── DEVELOPMENT_GUIDE.md # Guide de développement
```

## 📱 Fonctionnalités Principales

### Pack Essentiel (MVP)
- **F1**: Catalogue et recherche de boxes
- **F2**: Tunnel de réservation multi-étapes
- **F3**: Paiement sécurisé avec Stripe
- **F4**: Portail client avec documents

### Pack Confort (Optionnel)
- **F9**: Dashboard admin avec KPIs
- **F10**: Programme de fidélisation
- **F11**: Ventes additionnelles

## 🧪 Tests

```bash
# Tests unitaires
npm run test

# Tests E2E
npm run test:e2e

# Coverage
npm run test:coverage
```

## 🔧 Scripts Disponibles

```bash
npm run dev          # Développement
npm run build        # Build production
npm run start        # Start production
npm run lint         # Linting
npm run typecheck    # TypeScript check
npm run test         # Tests
```

## 🔐 Sécurité

- Conformité OWASP Top 10
- PCI DSS SAQ A pour les paiements
- RGPD avec suppression des données à 30 jours
- Authentification MFA via Clerk

## 📊 Performance

- INP < 200ms
- LCP < 1.8s
- Disponibilité ≥ 99.5%
- Tests de charge jusqu'à 100 utilisateurs simultanés

## 🤝 Contribution

Voir [DEVELOPMENT_GUIDE.md](./DEVELOPMENT_GUIDE.md) pour les guidelines de développement.

## 📄 Licence

Propriétaire - Tous droits réservés

## 📞 Support

Pour toute question technique, consulter la documentation ou contacter l'équipe de développement.