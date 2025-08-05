# Create Zenbox Feature

Generate a complete feature implementation following Zenbox architecture patterns.

When I use this command with a feature name (e.g., `/create-feature reservation-tunnel`), you should:

1. First enter plan mode to design the feature architecture
2. Create a detailed plan in `.claude/tasks/FEATURE_NAME.md`
3. Ask for my approval before proceeding
4. Once approved, implement:
   - Database schema (Payload collections)
   - API endpoints
   - Frontend components (with Shadcn UI)
   - TypeScript types
   - Zod validation schemas
   - Unit tests
   - E2E test scenarios

Follow SOLID principles and ensure RGPD compliance for any personal data handling.