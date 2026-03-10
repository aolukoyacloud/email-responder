# Contributing to Email Responder

Thanks for your interest in improving this tool! Here's how to contribute.

## Quick Start for Contributors

1. Fork the repo
2. Clone your fork
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test: `python test.py`
6. Commit and push
7. Open a PR

## What to Contribute

### High-value additions:
- Better prompt engineering for specific use cases (apologies, requests, declines, etc.)
- Additional CLI flags and modes
- Integration with email clients (Gmail, Outlook APIs)
- Web UI wrapper for non-technical users
- Better error handling and user feedback
- Performance optimizations

### Please avoid:
- Breaking changes to the config format without migration path
- Dependencies that aren't cross-platform
- Features that require external services beyond Anthropic API

## Testing Your Changes

Before submitting a PR:

```bash
# Run the test suite
python test.py

# Test the setup wizard
python setup.py

# Test the main tool (you'll need an API key)
echo "Test draft" | python rewrite.py --context "Test"
```

## Code Style

- Follow PEP 8
- Use descriptive variable names
- Add docstrings to functions
- Keep functions focused and single-purpose
- Comment anything non-obvious

## Project Structure

```
email-responder/
├── config.py       # Config loading and system prompt generation
├── setup.py        # Interactive setup wizard
├── rewrite.py      # Main CLI tool
├── test.py         # Test suite
└── README.md       # User-facing docs
```

## Common Enhancement Patterns

### Adding a new CLI flag:
1. Add argument to `argparse` in `rewrite.py`
2. Pass the value through to `rewrite_email()`
3. Update the prompt construction logic
4. Update README with example usage

### Adding a new config option:
1. Add field to `.env.example`
2. Update `load_config()` in `config.py`
3. Update `get_system_prompt()` to use it
4. Update `setup.py` wizard to prompt for it
5. Document in README

### Adding a new rewrite mode:
1. Add a new flag to `rewrite.py`
2. Modify the user message construction in `rewrite_email()`
3. Test with various inputs
4. Document the mode in README

## Submitting a PR

Good PR checklist:
- [ ] Tests pass locally
- [ ] New code has comments
- [ ] README updated if user-facing
- [ ] No breaking changes (or clearly documented migration)
- [ ] Commit messages are clear
- [ ] PR description explains the "why"

## Questions?

Open an issue! I'm happy to discuss ideas before you spend time coding.

## License

By contributing, you agree your code will be released under the project's MIT license.
