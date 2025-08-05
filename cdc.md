# Cahier des charges fonctionnel – Plateforme de self‑stockage 100 % automatisée

**Version 1.5 – 24 juin 2025 (Proposition commerciale enrichie)**
*Cette version intègre les fonctionnalités commerciales additionnelles et clarifie les deux périmètres MVP.*

---

## 0. Table des matières

1. Objet et portée du document
2. Contexte projet
3. Objectifs mesurables (KPIs – périmètre technique)
4. Exigences fonctionnelles V1 (contractuel)
5. Exigences non fonctionnelles
6. Architecture cible (proposition technique)
7. Plan qualité & traçabilité
8. Planning prévisionnel
9. Budget CAPEX / OPEX détaillé
10. Gouvernance & livrables
11. Maintenance & SLA
12. Gestion des risques
13. Propriété intellectuelle & licence
14. Questions à valider par le client
15. Annexes

---

## 1. Objet et portée du document

Le présent **Cahier des Charges Fonctionnel (CDC)** définit le périmètre **technique** minimum viable (**V1**) de la plateforme de réservation et de gestion de boxes de stockage. Les indicateurs commerciaux (taux d’occupation, CA, etc.) **relèvent exclusivement du client** ; l’engagement du prestataire se limite à la conformité fonctionnelle et non‑fonctionnelle du produit.

---

## 2. Contexte projet

* Entrepôt de **700 m²** – ouverture cible : *janvier 2026*.
* Trafic estimé : < 100 visites / jour durant les 6 premiers mois.
* Site non managé → automatisation complète : réservation → paiement → contrôle d’accès.

---

## 3. Objectifs mesurables (KPIs – périmètre technique)

| Code | Indicateur                 | Cible V1        | Source               |
| ---- | -------------------------- | --------------- | -------------------- |
| K1   | Temps moyen de réservation | < 5 min         | Logs Stripe + GA4    |
| K2   | Parcours sans support      | ≥ 95 %          | Tickets Jira         |
| K3   | INP mobile 4G              | < 200 ms        | Lighthouse CI        |
| K4   | Disponibilité service      | ≥ 99,5 % / mois | Datadog + Statuspage |
| K5   | Couverture tests           | ≥ 80 % lignes   | Vitest               |

---

## 4. Exigences fonctionnelles V1 (contractuel)

Le périmètre est proposé en deux packs pour répondre à des stratégies différentes :

*   **Pack Essentiel :** Cible un retour sur investissement maximal en automatisant à 100% le parcours client.
*   **Pack Confort :** Ajoute l'automatisation des tâches de gestion pour le propriétaire.

| #   | Fonctionnalité          | Description                                        | Pack Essentiel | Pack Confort     |
| --- | ----------------------- | -------------------------------------------------- | -------------- | ---------------- |
| F1  | Catalogue & recherche   | Grille, filtres, fiche box, affichage rareté, avis.| ✅ Inclus      | ✅ Inclus        |
| F2  | Tunnel de réservation   | 4 étapes : box → client → paiement → confirmation. | ✅ Inclus      | ✅ Inclus        |
| F3  | Paiement & abonnement   | Stripe Checkout (CB, SEPA), gestion SCA.           | ✅ Inclus      | ✅ Inclus        |
| F4  | Espace client           | Factures, support par e-mail.                      | ✅ Inclus      | ✅ Inclus        |
| F5  | E‑mails transactionnels | Réservation, fin de contrat, impayé J+1.           | ✅ Inclus      | ✅ Inclus        |
| F6  | Levier commercial       | Alerte e-mail pour les box qui se libèrent.        | ✅ Inclus      | ✅ Inclus        |
| F7  | Export comptable        | Envoi mensuel auto. des factures (PDF/CSV).        | ✅ Inclus      | ✅ Inclus        |
| F8  | Contrat & signature     | Génération PDF envoyée par e-mail.                 | ✅ Inclus      | ✅ **Signature Yousign** |
| F9  | Tableau de bord admin   | Suivi KPIs (taux d'occupation, CA), logs.          | ❌ Manuel      | ✅ **Inclus**        |
| F10 | Levier de rétention     | Programme de parrainage, remise préavis.           | ❌ Option V2   | ✅ Inclus        |
| F11| Levier commercial | Vente de services additionnels (assurance...). | ✅ Inclus            | ✅ Inclus          |

*R‑T‑L\* = Requirement, Test, Livrable – cf. Matrice Annexe A (à adapter selon l'option choisie)*

---

## 5. Exigences non fonctionnelles

| Catégorie     | Exigence                                                 |
|:--------------|:---------------------------------------------------------|
| Performance   | INP < 200 ms, LCP < 1,8 s                                | 
| Charge        | 50 req/s lecture, 5 req/s écriture                       |
| Sécurité      | OWASP Top 10 (2025), PCI DSS v4 SAQ A, PSD2 SCA, TLS 1.3 |
| Données       | RGPD : droit à l’oubli ≤ 30 j                            |
| Accessibilité | WCAG 2.1 AA                                              |
| Sauvegarde    | RPO 1 h, RTO 4 h                                         |
| Observabilité | Datadog (APM + logs) + Sentry                            |
| Scalabilité   | Serverless autoscale (Vercel + Payload Edge)             |

---

## 6. Architecture cible (proposition technique)

| Couche             | Solution                                                                                                | Rationale              |
|:-------------------|:--------------------------------------------------------------------------------------------------------|:-----------------------|
| Front              | **Next.js 15** + TypeScript + Tailwind                                                                  | SSR performant         |
| Back               | **Payload CMS** (Node) sur Vercel Edge                                                                  | Headless + API         |
| DB                 | **PostgreSQL Aiven** (EU)                                                                               | SLA 99,99 %            |
| Auth               | Clerk.dev                                                                                               | OAuth2 + MFA           |
| Médias             | Cloudinary EU                                                                                           | CDN                    |
| Paiement           | Stripe Payments + Billing                                                                               | PCI & PSD2             |
| Signature          | Yousign v3                                                                                              | Archivage légal 10 ans |
| Smart-lock         | Fournisseur à choisir (Annexe C1)                                                                       | API REST + Webhooks    |
| CI/CD              | GitHub Actions → Vercel preview protégé                                                                 | Staging                |
| IaC & PRA          | Terraform + runbook pg_dump/restore                                                                     | RTO 4 h                |
| IA Vision (option) | Google Cloud Vision API **ou** OpenAI Vision + micro‑service Python (FastAPI) + dataset images annotées | Non inclus MVP         |

---

## 7. Plan qualité & traçabilité

| Phase       | KPI                       | Outil            |
| ----------- | ------------------------- | ---------------- |
| Unit        | ≥ 80 % coverage           | Vitest           |
| Intégration | 100 % scénarios critiques | Jest + Supertest |
| E2E         | ≥ 90 % parcours clé       | Playwright       |
| Perf        | INP/LCP OK                | Lighthouse CI    |
| Sécu        | ZAP clean                 | GH Actions       |
| Pentest     | Bloquant Go‑live          | PASSI            |

---

## 8. Planning prévisionnel

| Phase                         | Dates 2025              | Livrables clés                        |
| ----------------------------- | ----------------------- | ------------------------------------- |
| 0 Kick‑off & cadrage          | 19 juin → 05 juil.      | Backlog, CDC signé                    |
| 1 UX / UI                     | 06 juil. → 02 août      | Wireframes, design system             |
| 2 Dev MVP (F1–F4)             | 05 août → 30 sept.      | Vitrine + tunnel réservation          |
| 3 Intégrations externes       | 01 oct. → 31 oct.       | Stripe, Yousign, prototype smart‑lock |
| 4 Tests & conformité RGPD/PCI | 03 nov. → 28 nov.       | Rapport tests + audit RGPD            |
| 5 Beta interne                | 01 déc. → 12 déc.       | Sandbox client                        |
| 6 Go‑live                     | 19 déc.                 | Mise en production                    |
| 7 Hypercare                   | 20 déc. → 20 janv. 2026 | Correctifs P1                         |

***Note :** Ce planning est basé sur l'**Option B (MVP Confort)**. L'Option A, plus ciblée, pourrait permettre un Go-live 2 à 3 semaines plus tôt. Une marge de 20 jours est intégrée en phase 4-5 pour absorber les retards potentiels (ex. : smart-lock, audits RGPD) et garantir le Go-live.*

---

## 9. Budget CAPEX / OPEX détaillé

### 9.1 CAPEX (Investissement initial)

#### 9.1.1 Pack Essentiel (Budget : 13 900 € HT)

**Objectif :** Maximiser le retour sur investissement en se concentrant sur un parcours client 100% autonome.

| Poste                  | Montant    |
| ---------------------- | ---------- |
| UX/UI (Parcours client) | 1 500 € |
| Développement Front (Next.js, Tailwind) | 5 500 € |
| Développement Back & API (PayloadCMS) | 4 500 € |
| Intégration (Stripe Checkout) | 1 000 € |
| Qualité & Tests (CI/CD) | 1 400 € |
| **Total CAPEX Essentiel** | **13 900 €** |

#### 9.1.2 Pack Confort (Budget : 19 500 € HT)

**Objectif :** Automatiser la gestion interne pour le propriétaire en plus du parcours client.

| Poste                  | Montant    |
| ---------------------- | ---------- |
| **Pack Essentiel**     | **13 900 €** |
| Intégration **Yousign** (Signature auto) | 2 000 € |
| **Tableau de bord admin** (UI & Logique) | 2 500 € |
| Levier de rétention (Parrainage, etc.) | 1 100 € |
| **Total CAPEX Confort** | **19 500 €** |

### 9.2 Options Complémentaires (Post-V1)

#### 9.2.1 Option IA Vision (État des lieux)

| Niveau          | Description                                                              | Budget Add-on |
| --------------- | ------------------------------------------------------------------------ | ------------- |
| 1. **Manuel**   | Validation manuelle des photos (inclus dans les packs).                  | **0 €**       |
| 2. **Assistance IA** | L'IA analyse et suggère des actions, l'humain valide.                  | **+ 4 000 €** |
| 3. **Automatisation IA** | L'IA valide ou rejette les états des lieux de manière autonome. | **+ 8 000 €** |

### 9.3 OPEX (Coûts de fonctionnement)

Les coûts de fonctionnement sont basés sur un modèle **pay-as-you-go** pour s'adapter au trafic réel. L'estimation ci-dessous est basée sur un démarrage (~100 visites/jour).

| Service             | Coût estimé / mois | Rôle                       |
| ------------------- | ------------------ | -------------------------- |
| Hébergement (Vercel)| ≈ 20-40 €          | Site web & Fonctions API   |
| Base de données     | ≈ 20 €             | Stockage données clients   |
| E-mails & Médias    | ≈ 15 €             | Notifications & stockage   |
| **Total estimé**    | **≈ 55-75 € / mois** | **(Hors frais Stripe, Yousign, etc.)** |

***Note sur les frais variables :** Pour un CA de 5 000 €/mois, les frais Stripe (1.5% + 0.25€/tx) seraient d'environ 85-100 €/mois. Les frais SMS (alertes) sont estimés à moins de 20 €/mois.*

### 9.4 Modalités de paiement

* 30 % à la commande (signature CDC sur l'option choisie)
* 40 % fin phase 3
* 30 % Go‑live

---

## 10. Gouvernance & livrables

| Instance        | Fréquence    | Participants      | Objectif             |
| --------------- | ------------ | ----------------- | -------------------- |
| Stand‑up visio  | Hebdo 15 min | PM + Dev + Client | Suivi avancement     |
| Comité projet   | Mensuel      | Direction + PM    | Décisions & risques  |
| Comité Go/No‑Go | Fin phase 4  | Client, CTO, DAF  | Autoriser production |

**Livrables principaux** : code source (accès Git privé), documentation technique complète (PDF + Confluence), guide utilisateur, rapport tests/pentest, PV de recette signé, **rapport d'audit d'accessibilité (WCAG 2.1 AA)**, et **modèles pour la conformité RGPD (politique de confidentialité, bannière cookies)**.

---

## 11. Maintenance & SLA

| Pack                     | Délai P1          | Interventions / mois | Tarif HT   |
| ------------------------ | ----------------- | -------------------- | ---------- |
| Garantie M0 (**3 mois**)     | Best‑effort ≤ J+2 | Correctifs P1        | Inclus     |
| **M1 Standard (option)** | J+8 h ouvrées     | 4 h                  | 300 €/mois |
| M2 Premium (option)      | 2 h (24/7)        | 8 h                  | 600 €/mois |

*Aucune maintenance n’est incluse au‑delà des 3 premiers mois de garantie.*

---

## 12. Gestion des risques

| Risque                          | Prob. | Impact | Plan de mitigation                         |
| ------------------------------- | ----- | ------ | ------------------------------------------ |
| Retard livraison smart‑lock     | M     | H      | Choix fournisseur D‑60 + cadenas fallback  |
| Dépendance ressource unique     | M     | M      | Contrat cadre freelance + onboarding 2 sem |
| Fluctuation fees Stripe/Yousign | L     | M      | Seuil alerte budget mensuel                |
| Non‑conformité RGPD / PCI       | L     | H      | Audit phase 4 + pentest                    |
| **Défaillance service tiers**   | L     | H      | Architecture modulaire, alternatives identifiées |
| Variation coûts SMS             | L     | M      | Plafond mensuel 50 € + alertes             |

---

## 13. Propriété intellectuelle & licence

Le prestataire **conserve la propriété intégrale** du code source et des composants génériques. Le client dispose d’une **licence d’utilisation perpétuelle, non‑exclusive** sur la version livrée.

> **Option rachat du code** : cession exclusive possible moyennant un buy‑out équivalent à **25 % du CAPEX** (exercée avant Go‑live), offrant un coût de sortie raisonnable.

---



---