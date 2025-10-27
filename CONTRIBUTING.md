# Contributing to Campus Safety System

Thank you for your interest in contributing to the Campus Safety System! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues

1. Check existing issues to avoid duplicates
2. Use the issue templates when available
3. Provide detailed information:
   - OS and Python version
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots/logs if applicable

### Suggesting Features

1. Check existing feature requests
2. Describe the use case and benefits
3. Consider implementation complexity
4. Provide mockups or examples if possible

### Code Contributions

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Update documentation
6. Commit with clear messages
7. Push to your fork
8. Create a Pull Request

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Git
- Virtual environment (recommended)

### Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/campus-safety-system.git
cd campus-safety-system

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt
```

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_detectors.py

# Run with coverage
python -m pytest --cov=detectors
```

## 📝 Code Style

### Python Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and small
- Use meaningful variable names

### Example

```python
def detect_fall(self, person_id: int, bbox: List[float], timestamp: float) -> Tuple[bool, str]:
    """
    Detect if a person has fallen based on bounding box aspect ratio.
    
    Args:
        person_id: Unique identifier for the person
        bbox: Bounding box coordinates [x1, y1, x2, y2]
        timestamp: Current timestamp
        
    Returns:
        Tuple of (is_fall, alert_message)
    """
    # Implementation here
    pass
```

### Commit Messages

Use clear, descriptive commit messages:

```
feat: add violence detection module
fix: resolve camera initialization error
docs: update installation instructions
test: add unit tests for fall detector
refactor: optimize YOLO inference performance
```

## 🧪 Testing Guidelines

### Unit Tests

- Test individual functions and methods
- Use descriptive test names
- Test edge cases and error conditions
- Mock external dependencies

### Integration Tests

- Test module interactions
- Test with real camera feeds
- Test UI components
- Test configuration loading

### Test Structure

```
tests/
├── unit/
│   ├── test_detectors/
│   ├── test_ui/
│   └── test_config/
├── integration/
│   ├── test_system_integration.py
│   └── test_ui_integration.py
└── fixtures/
    ├── test_videos/
    └── test_images/
```

## 📚 Documentation

### Code Documentation

- Write clear docstrings
- Include type hints
- Document complex algorithms
- Provide usage examples

### User Documentation

- Update README.md for new features
- Add screenshots for UI changes
- Update installation instructions
- Document configuration options

### API Documentation

- Document public APIs
- Include parameter descriptions
- Provide return value details
- Add usage examples

## 🔍 Code Review Process

### For Contributors

1. Ensure all tests pass
2. Update documentation
3. Follow coding standards
4. Respond to review feedback
5. Keep PRs focused and small

### For Reviewers

1. Check code quality and style
2. Verify tests are adequate
3. Test functionality manually
4. Provide constructive feedback
5. Approve when ready

## 🚀 Release Process

### Version Numbering

We use semantic versioning (MAJOR.MINOR.PATCH):

- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes (backward compatible)

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] Version number updated
- [ ] Changelog updated
- [ ] Release notes written
- [ ] Tag created

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment**:
   - OS version
   - Python version
   - Package versions

2. **Steps to Reproduce**:
   - Clear, numbered steps
   - Expected behavior
   - Actual behavior

3. **Additional Information**:
   - Screenshots
   - Error logs
   - Configuration files

## 💡 Feature Requests

When suggesting features:

1. **Problem Description**:
   - What problem does this solve?
   - Who would benefit?

2. **Proposed Solution**:
   - How should it work?
   - Any design considerations?

3. **Alternatives**:
   - Other ways to solve this?
   - Workarounds currently available?

## 📞 Getting Help

- 💬 **Discussions**: Use GitHub Discussions for questions
- 🐛 **Issues**: Use GitHub Issues for bugs and features
- 📧 **Email**: Contact maintainers directly for sensitive issues
- 📖 **Documentation**: Check existing docs and wiki

## 🏆 Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Project documentation
- GitHub contributors page

## 📋 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).

### Enforcement

Instances of abusive, harassing, or otherwise unacceptable behavior may be reported by contacting the project team. All complaints will be reviewed and investigated.

---

Thank you for contributing to Campus Safety System! 🎉
