# Test Payment Integration

Create and run comprehensive tests for Stripe payment integration.

## Test Scenarios:
1. Successful payment with CB (French card)
2. Successful SEPA direct debit setup
3. SCA (Strong Customer Authentication) flow
4. Payment failure scenarios
5. Subscription creation and management
6. Invoice generation
7. Refund processing
8. Webhook handling

For each scenario:
- Create test fixtures
- Write integration tests
- Mock Stripe responses
- Validate RGPD compliance
- Test error handling
- Verify French localization

Use Stripe test mode and document test card numbers for team reference.