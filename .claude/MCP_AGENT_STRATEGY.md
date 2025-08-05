# Stratégie MCP et Agents pour Zenbox

## Vue d'ensemble

Cette stratégie définit comment utiliser efficacement les serveurs MCP et les agents Claude pour développer la plateforme Zenbox en évitant le code spaghetti et en maintenant une architecture propre.

## 1. Architecture cible et principes

### 1.1 Domain-Driven Design (DDD)
```
src/
├── domain/              # Logique métier pure
│   ├── box/            # Contexte Box (entités, value objects)
│   ├── reservation/    # Contexte Réservation
│   ├── customer/       # Contexte Client
│   └── billing/        # Contexte Facturation
├── application/        # Cas d'usage et orchestration
├── infrastructure/     # Adaptateurs externes
└── presentation/       # UI et API
```

### 1.2 Principes SOLID appliqués
- **S**: Chaque module a une responsabilité unique
- **O**: Extensions via plugins, pas modifications
- **L**: Interfaces bien définies pour chaque service
- **I**: Interfaces ségrégées par domaine
- **D**: Injection de dépendances systématique

## 2. Mapping MCP Servers → Besoins projet

### 2.1 Context7 (Documentation & Patterns)
**Utilisation principale**: Recherche de patterns et bonnes pratiques

**Cas d'usage Zenbox**:
- Configuration Next.js 15 App Router optimale
- Patterns Stripe pour abonnements récurrents
- Intégration Clerk.dev avec Next.js
- Patterns de sécurité OWASP pour e-commerce

**Workflow type**:
```bash
# Avant d'implémenter une fonctionnalité
--c7 "Next.js 15 server components best practices"
--c7 "Stripe recurring billing European regulations"
```

### 2.2 Sequential (Analyse complexe)
**Utilisation principale**: Décisions architecturales et résolution de problèmes

**Cas d'usage Zenbox**:
- Conception du modèle de données multi-tenant
- Stratégie de cache pour catalogue de boxes
- Architecture de file d'attente pour emails
- Analyse de performance du tunnel de réservation

**Workflow type**:
```bash
--seq --think-hard "Analyser l'architecture optimale pour gérer 
les disponibilités en temps réel avec cache Redis et webhooks"
```

### 2.3 Magic (UI Components)
**Utilisation principale**: Génération de composants UI réutilisables

**Cas d'usage Zenbox**:
- Composants du catalogue de boxes (cards, filtres)
- Tunnel de réservation multi-étapes
- Dashboard admin avec graphiques
- Portail client responsive

**Workflow type**:
```bash
--magic "Créer un composant BoxCard accessible WCAG 2.1 AA 
avec état disponible/réservé et animations performantes"
```

### 2.4 Playwright (Testing & Validation)
**Utilisation principale**: Tests E2E et validation de performance

**Cas d'usage Zenbox**:
- Parcours complet de réservation
- Tests de charge du catalogue
- Validation des Core Web Vitals
- Tests multi-navigateurs du paiement

**Workflow type**:
```bash
--play "Tester le parcours de réservation complet avec 
interruption réseau pendant le paiement Stripe"
```

### 2.5 Stripe MCP (Paiements)
**Utilisation principale**: Configuration et gestion des paiements

**Cas d'usage Zenbox**:
- Configuration des produits et prix
- Création d'abonnements récurrents
- Gestion des webhooks
- Exports comptables

**Workflow type**:
```bash
mcp__stripe__create_product --name "Box 5m²" 
mcp__stripe__create_price --recurring monthly
```

## 3. Stratégie d'utilisation des Agents

### 3.1 Architect Agent
**Quand l'utiliser**:
- Conception initiale de chaque feature
- Définition des boundaries entre modules
- Choix de patterns architecturaux
- Revue de scalabilité

**Exemple F1 (Catalogue)**:
```bash
--persona-architect --seq
"Concevoir l'architecture du catalogue de boxes avec:
- Gestion temps réel des disponibilités
- Cache distribué pour performance
- Event sourcing pour l'historique
- API GraphQL ou REST?"
```

### 3.2 Frontend Agent
**Quand l'utiliser**:
- Développement des composants UI
- Optimisation des performances client
- Implémentation de l'accessibilité
- Responsive design

**Exemple F2 (Tunnel réservation)**:
```bash
--persona-frontend --magic
"Implémenter un tunnel de réservation en 3 étapes avec:
- Validation temps réel
- Sauvegarde automatique
- Indicateur de progression
- Support mobile-first"
```

### 3.3 Backend Agent
**Quand l'utiliser**:
- APIs et logique serveur
- Intégrations externes
- Gestion des transactions
- Sécurité des données

**Exemple F3 (Paiement)**:
```bash
--persona-backend --c7 --stripe
"Implémenter le paiement sécurisé avec:
- Tokenisation Stripe
- Validation PCI-DSS
- Retry logic pour échecs
- Webhooks idempotents"
```

### 3.4 Security Agent
**Quand l'utiliser**:
- Analyse des vulnérabilités
- Implémentation auth/authz
- Conformité RGPD
- Audit de sécurité

**Exemple F4 (Portail client)**:
```bash
--persona-security --seq
"Sécuriser le portail client avec:
- MFA via Clerk
- Session management
- Rate limiting
- Audit trail complet"
```

### 3.5 QA Agent
**Quand l'utiliser**:
- Stratégie de tests
- Scénarios E2E
- Tests de charge
- Validation de qualité

**Exemple F1-F4 (MVP)**:
```bash
--persona-qa --play
"Créer une suite de tests pour le MVP couvrant:
- Parcours critiques (réservation, paiement)
- Tests de régression
- Performance sous charge
- Compatibilité navigateurs"
```

## 4. Workflows intégrés par feature

### 4.1 F1: Catalogue et recherche
```bash
# 1. Architecture
--persona-architect --seq
"Concevoir système de recherche avec filtres dynamiques et tri"

# 2. Backend
--persona-backend --c7
"Implémenter API catalogue avec pagination et cache Redis"

# 3. Frontend  
--persona-frontend --magic
"Créer interface de recherche responsive avec filtres temps réel"

# 4. Tests
--persona-qa --play
"Tester recherche avec 1000 boxes et 50 utilisateurs simultanés"
```

### 4.2 F2-F3: Tunnel de réservation et paiement
```bash
# 1. Architecture flux
--persona-architect --seq --think-hard
"Concevoir machine d'état pour tunnel réservation multi-étapes"

# 2. Intégration Stripe
--persona-backend --stripe
"Configurer produits, prix et logique d'abonnement"

# 3. UI du tunnel
--persona-frontend --magic --c7
"Implémenter tunnel accessible avec gestion d'erreurs"

# 4. Sécurité
--persona-security --seq
"Auditer flux de paiement pour conformité PCI-DSS"
```

### 4.3 F4: Portail client
```bash
# 1. Architecture
--persona-architect
"Définir structure modulaire du portail (profil, contrats, factures)"

# 2. Auth avec Clerk
--persona-backend --c7
"Intégrer Clerk avec Next.js middleware et RBAC"

# 3. Interface
--persona-frontend --magic
"Créer dashboard client avec navigation intuitive"

# 4. Tests
--persona-qa --play
"Valider parcours client complets avec différents profils"
```

## 5. Patterns anti-spaghetti

### 5.1 Séparation des préoccupations
```typescript
// ❌ ÉVITER: Logique métier dans les composants
export function BoxCard({ box }) {
  const price = box.surface * 15 + (box.floor > 0 ? 10 : 0);
  // ...
}

// ✅ PRÉFÉRER: Domain model
// domain/box/Box.ts
export class Box {
  calculatePrice(): Money {
    return this.pricing.calculate(this);
  }
}

// presentation/components/BoxCard.tsx
export function BoxCard({ box }: { box: Box }) {
  const price = box.calculatePrice();
  // ...
}
```

### 5.2 Dependency Injection
```typescript
// ❌ ÉVITER: Dépendances hardcodées
export async function createReservation(data) {
  const stripe = new Stripe(process.env.STRIPE_KEY);
  const email = new EmailService();
  // ...
}

// ✅ PRÉFÉRER: Injection
export class CreateReservationUseCase {
  constructor(
    private payment: PaymentGateway,
    private notifications: NotificationService,
    private repository: ReservationRepository
  ) {}
}
```

### 5.3 Event-Driven Architecture
```typescript
// ✅ Découplage via événements
export class ReservationService {
  async confirm(id: string) {
    const reservation = await this.repo.confirm(id);
    
    // Publier événements pour actions asynchrones
    await this.events.publish(new ReservationConfirmed(reservation));
    
    return reservation;
  }
}

// Handlers découplés
export class EmailHandler {
  @OnEvent(ReservationConfirmed)
  async sendConfirmation(event: ReservationConfirmed) {
    // Logique d'envoi d'email
  }
}
```

## 6. Stratégie de tests

### 6.1 Pyramide de tests
```
E2E (10%)        --play
  ↓
Integration (30%) --seq + --c7  
  ↓
Unit (60%)       Native Vitest
```

### 6.2 Tests par couche
```typescript
// Domain: Tests unitaires purs
describe('Box.calculatePrice', () => {
  it('should apply floor premium', () => {
    const box = new Box({ surface: 10, floor: 2 });
    expect(box.calculatePrice()).toEqual(Money.EUR(170));
  });
});

// Application: Tests d'intégration
describe('CreateReservationUseCase', () => {
  it('should orchestrate payment and notification', async () => {
    const mocks = createMocks();
    const useCase = new CreateReservationUseCase(...mocks);
    // ...
  });
});

// E2E: Parcours complets
test('complete reservation flow', async ({ page }) => {
  await page.goto('/boxes');
  await page.click('[data-testid="box-5m2"]');
  // ...
});
```

## 7. Monitoring et observabilité

### 7.1 Architecture de monitoring
```typescript
// ✅ Instrumentation métier
export class ReservationMetrics {
  private counter = new Counter({
    name: 'reservations_total',
    help: 'Total reservations by status',
    labelNames: ['status', 'box_type']
  });

  recordReservation(reservation: Reservation) {
    this.counter.inc({
      status: reservation.status,
      box_type: reservation.box.type
    });
  }
}
```

### 7.2 Alerting intelligent
```yaml
# datadog/monitors.yaml
reservation_tunnel_abandonment:
  query: |
    avg(last_5m):
    (sum:tunnel.step.completed{step:payment} / 
     sum:tunnel.step.completed{step:selection}) < 0.7
  message: "Taux d'abandon tunnel > 30%"
  priority: P2
```

## 8. Exemples de commandes optimales

### 8.1 Démarrage d'une nouvelle feature
```bash
# 1. Analyse et architecture
/analyze --persona-architect --seq --think-hard @cdc.md 
"Quelle architecture pour F5 (emails transactionnels) 
avec retry, templates multilingues et tracking?"

# 2. Implémentation guidée
/implement --persona-backend --c7 --wave-mode
"Implémenter service d'emails avec:
- Queue Redis Bull
- Templates Handlebars  
- Provider Resend
- Monitoring des bounces"
```

### 8.2 Refactoring intelligent
```bash
/improve --persona-refactorer --seq --wave-mode
"Refactorer le module de réservation pour:
- Séparer la logique métier des contrôleurs
- Introduire des domain events
- Améliorer la testabilité
- Garder la compatibilité API"
```

### 8.3 Audit de sécurité
```bash
/analyze --persona-security --seq --ultrathink
"Audit complet de sécurité du tunnel de paiement:
- Flux de données sensibles
- Conformité PCI-DSS
- Vulnérabilités OWASP Top 10
- Recommandations prioritaires"
```

## 9. Checklist anti-spaghetti

Avant chaque commit, vérifier:

- [ ] La logique métier est dans le domaine, pas dans l'UI
- [ ] Les dépendances sont injectées, pas hardcodées  
- [ ] Les erreurs sont gérées explicitement
- [ ] Les tests unitaires passent
- [ ] Le code suit les conventions du projet
- [ ] Les types TypeScript sont stricts
- [ ] La documentation est à jour
- [ ] Les logs sont structurés et utiles

## 10. Conclusion

Cette stratégie permet de:
- **Maximiser** la productivité avec les outils IA
- **Maintenir** une architecture propre et évolutive
- **Éviter** la dette technique et le code spaghetti
- **Garantir** la qualité et la maintenabilité

L'utilisation combinée des MCP et agents, guidée par ces principes, permet de livrer rapidement tout en conservant les standards professionnels exigés pour une plateforme e-commerce critique.