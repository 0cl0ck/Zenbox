# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Context

This is a **self-storage platform** (Zenbox) project based on a French functional specification document (cdc.md). The platform aims to provide 100% automated box rental management for a 700m² warehouse opening in January 2026.

## Key Business Requirements

### Core Features (V1)
- **F1-F3**: Catalog, search, and reservation tunnel with Stripe payment integration
- **F4-F7**: Customer portal, transactional emails, commercial alerts, and accounting exports
- **F8**: Contract generation (PDF) with optional Yousign electronic signature
- **F9**: Admin dashboard for KPI tracking (optional in Pack Essentiel)
- **F10-F11**: Retention programs and additional service sales

### Technical Requirements
- Performance: INP < 200ms, LCP < 1.8s
- Availability: ≥ 99.5% monthly
- Security: OWASP Top 10, PCI DSS v4 SAQ A, PSD2 SCA compliance
- Accessibility: WCAG 2.1 AA
- GDPR compliance with 30-day data deletion

## Proposed Technology Stack

- **Frontend**: Next.js 15 + TypeScript + Tailwind CSS
- **Backend**: Payload CMS (Node.js) on Vercel Edge
- **Database**: PostgreSQL on Aiven (EU)
- **Authentication**: Clerk.dev (OAuth2 + MFA)
- **Media**: Cloudinary EU
- **Payments**: Stripe Payments + Billing
- **E-signature**: Yousign v3
- **CI/CD**: GitHub Actions → Vercel
- **Monitoring**: Datadog + Sentry

## Development Guidelines

### Code Organization
Structure the project following Next.js 15 App Router conventions:
- `/app` - Pages and API routes
- `/components` - Reusable UI components
- `/lib` - Utilities and shared logic
- `/payload` - CMS configuration and collections
- `/types` - TypeScript type definitions

### Testing Strategy
- Unit tests: ≥ 80% coverage with Vitest
- Integration tests: 100% critical scenarios with Jest + Supertest
- E2E tests: ≥ 90% key user journeys with Playwright
- Performance tests: Lighthouse CI for Core Web Vitals

### Security Considerations
- Implement proper input validation and sanitization
- Use environment variables for all secrets
- Enable CORS with appropriate origins
- Implement rate limiting on API endpoints
- Follow OWASP secure coding practices

### Common Development Commands

When the project is set up, typical commands will include:
```bash
# Development
npm run dev          # Start development server
npm run build        # Build for production
npm run preview      # Preview production build

# Testing
npm run test         # Run unit tests
npm run test:e2e     # Run E2E tests
npm run test:coverage # Generate coverage report

# Code Quality
npm run lint         # Run ESLint
npm run typecheck    # Run TypeScript compiler
npm run format       # Format code with Prettier
```

### API Design Principles
- RESTful endpoints following standard conventions
- Consistent error handling with proper HTTP status codes
- Request/response validation using Zod schemas
- API versioning strategy (e.g., /api/v1/)

### Performance Optimization
- Implement proper caching strategies (React Query, SWR)
- Use Next.js Image component for optimized images
- Implement lazy loading for non-critical components
- Minimize bundle size with dynamic imports

### Deployment Considerations
- Environment-specific configurations (dev, staging, prod)
- Database migration strategy with version control
- Zero-downtime deployment practices
- Proper logging and error tracking setup

## Project Phases

1. **Phase 0**: Kickoff & Requirements (June-July 2025)
2. **Phase 1**: UX/UI Design (July-August 2025)
3. **Phase 2**: MVP Development F1-F4 (August-September 2025)
4. **Phase 3**: External Integrations (October 2025)
5. **Phase 4**: Testing & Compliance (November 2025)
6. **Phase 5**: Beta Testing (December 2025)
7. **Phase 6**: Go-Live (December 19, 2025)

## Important Notes

- The project has two package options: "Pack Essentiel" (13,900€) and "Pack Confort" (19,500€)
- Smart lock integration details are pending (see Annexe C1 in cdc.md)
- Optional AI Vision feature for property condition assessment is not included in V1
- 3-month warranty period included, with optional maintenance contracts available

## Plan & Review

### Before starting work
- Always in plan mode to make a plan
- After get the plan, make sure you Write the plan to .claude/tasks/TASK_NAME.md.
- The plan should be a detailed implementation plan and the reasoning behind them, as well as tasks broken down.
- If the task require external knowledge or certain package, also research to get latest knowledge (Use Task tool for research)
- Don't over plan it, always think MVP.
- Once you write the plan, firstly ask me to review it. Do not continue until I approve the plan.

### While implementing
- You should update the plan as you work.
- After you complete tasks in the plan, you should update and append detailed descriptions of the changes you made, so following tasks can be easily hand over to other engineers.