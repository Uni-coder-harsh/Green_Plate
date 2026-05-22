# Contributing to Green Plate

Thank you for your interest in contributing to Green Plate! This document outlines how to get started.

## Getting Started

1. **Fork the repository**
2. **Clone your fork**: `git clone <your-fork-url>`
3. **Create a feature branch**: `git checkout -b feature/your-feature-name`
4. **Make your changes**
5. **Commit your changes**: `git commit -m "Description of changes"`
6. **Push to your fork**: `git push origin feature/your-feature-name`
7. **Open a Pull Request**

## Development Workflow

### Backend Development
```bash
cd backend
pip install -r ../requirements.txt
uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

## Code Style

### Python
- Follow PEP 8 standards
- Use meaningful variable names
- Add docstrings to functions
- Use type hints where possible

### JavaScript/React
- Use ESLint configuration provided
- Run `npm run lint` before committing
- Use functional components
- Use meaningful component names

## Testing

### Backend Tests
```bash
pytest backend/ -v
```

### Frontend Tests
```bash
cd frontend
# Add test files as needed
npm test
```

## Commit Messages

Use clear, descriptive commit messages:
- ✅ Good: `feat: add carbon footprint calculation`
- ✅ Good: `fix: resolve CORS middleware issue`
- ❌ Bad: `update code`
- ❌ Bad: `fix bug`

## Pull Request Process

1. **Update documentation** if you've changed functionality
2. **Test your changes** thoroughly
3. **Add tests** for new features
4. **Keep commits clean** - squash related commits
5. **Write clear PR description** explaining what and why

## Reporting Bugs

1. **Check existing issues** first
2. **Include reproduction steps**
3. **Provide environment details** (OS, Python/Node version)
4. **Include error logs** or screenshots

## Feature Requests

1. **Check existing issues** first
2. **Describe the feature** clearly
3. **Explain the use case**
4. **Suggest implementation** if possible

## Areas for Contribution

-  Bug fixes
-  Documentation improvements
-  New features
-  Testing
-  UI/UX improvements
-  Performance optimization
-  Recipe database expansion
-  Carbon footprint data accuracy

## Questions?

Feel free to:
- Open an issue with your question
- Check existing discussions
- Contact the maintainers

## Code of Conduct

- Be respectful and inclusive
- Welcome diverse perspectives
- Provide constructive feedback
- Focus on the code, not the person

Thank you for contributing! 🌱
