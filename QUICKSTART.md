# Quick Start (60 seconds)

Too busy to read the full README? Here's the express version:

```bash
# 1. Clone and install
git clone https://github.com/yourusername/email-responder.git
cd email-responder
pip install -r requirements.txt

# 2. Configure (interactive wizard)
python setup.py

# 3. Use it
python rewrite.py
```

That's it. Paste your draft, get it rewritten in your voice.

## One-liner examples

```bash
# Basic rewrite
echo "Thanks for your email. Let me know if you need anything else." | python rewrite.py

# With context
python rewrite.py --draft "Can we push the deadline?" --context "Negotiating timeline"

# Multiple strategic approaches
python rewrite.py --strategies
```

## What gets asked during setup

1. Your name
2. How you sign off emails
3. 2-3 examples of messages you've written
4. Your default tone (e.g., "warm and direct")
5. Phrases you hate (e.g., "circle back")
6. Your Anthropic API key ([get one here](https://console.anthropic.com/))

## Need help?

- Full docs: [README.md](README.md)
- See it in action: `python demo.py`
- Problems? Open an issue
