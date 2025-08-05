# Pre-deployment Checklist

Run comprehensive checks before deploying to production.

## Validation Steps:
1. **Code Quality**
   - Run TypeScript compiler (no errors)
   - ESLint checks pass
   - No console.log statements
   - No hardcoded secrets

2. **Tests**
   - Unit tests: ≥80% coverage
   - Integration tests: All passing
   - E2E tests: Core flows validated

3. **Performance**
   - Lighthouse scores: INP < 200ms, LCP < 1.8s
   - Bundle size analysis
   - Database query optimization

4. **Security**
   - OWASP Top 10 compliance
   - Environment variables configured
   - CORS settings validated
   - Rate limiting enabled

5. **RGPD/Legal**
   - Privacy policy accessible
   - Cookie consent functional
   - Data retention configured

Generate deployment report and create git tag if all checks pass.