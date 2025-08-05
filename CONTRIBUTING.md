# Contributing to Zenbox

## 🚀 Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/zenbox.git`
3. Create a feature branch: `git checkout -b feature/amazing-feature`
4. Make your changes
5. Commit using conventional commits
6. Push to your fork: `git push origin feature/amazing-feature`
7. Open a Pull Request

## 📝 Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting, etc)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks
- `perf:` Performance improvements
- `ci:` CI/CD changes

Examples:
```bash
feat: add box availability real-time updates
fix: correct pricing calculation for premium boxes
docs: update API documentation for reservation endpoint
```

## 🌿 Branching Strategy

- `main` - Production-ready code
- `develop` - Integration branch
- `feature/*` - New features
- `fix/*` - Bug fixes
- `hotfix/*` - Urgent production fixes

## 🧪 Testing Requirements

- All new features must include tests
- Maintain minimum 80% code coverage
- Run tests before pushing: `npm test`
- E2E tests for critical user flows

## 💅 Code Style

- Use TypeScript strict mode
- Follow ESLint rules
- Format with Prettier
- Use meaningful variable names
- Add JSDoc comments for public APIs

## 🏗️ Architecture Guidelines

- Follow Domain-Driven Design principles
- Keep business logic in domain layer
- Use dependency injection
- Implement SOLID principles
- Avoid tight coupling

## 🔍 Code Review Checklist

Before submitting PR, ensure:

- [ ] Tests pass (`npm test`)
- [ ] Linting passes (`npm run lint`)
- [ ] TypeScript compiles (`npm run typecheck`)
- [ ] Documentation updated
- [ ] No console.logs in code
- [ ] Sensitive data not exposed
- [ ] Performance considered
- [ ] Accessibility maintained

## 🚨 Security

- Never commit secrets or API keys
- Use environment variables
- Validate all inputs
- Follow OWASP guidelines
- Report security issues privately

## 📊 Performance

- Lazy load components when possible
- Optimize images with Next.js Image
- Use React.memo for expensive components
- Profile before optimizing
- Maintain Core Web Vitals targets

## 🌍 Internationalization

- Use translation keys, not hardcoded text
- Support French as primary language
- Consider RTL languages for future
- Format dates/numbers correctly

## 🤝 Pull Request Process

1. Update documentation
2. Add/update tests
3. Ensure CI passes
4. Request review from maintainers
5. Address review feedback
6. Squash commits if requested
7. Celebrate when merged! 🎉

## ❓ Questions?

- Check existing issues first
- Use issue templates
- Be respectful and constructive
- Provide reproduction steps for bugs

Thank you for contributing to Zenbox! 🙏