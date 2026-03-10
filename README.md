# Email Responder

A personalized CLI tool that rewrites your email drafts to match your communication style using Claude AI.

## What It Does

- Rewrites email drafts in your personal voice
- Generates multiple strategic approaches for complex situations
- Learns from your example messages and preferences
- Works entirely from the command line

## Quick Start

1. **Clone the repo**
   ```bash
   git clone <your-repo-url>
   cd email-responder
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run setup wizard**
   ```bash
   python setup.py
   ```
   
   The wizard will ask you:
   - Your name and preferred sign-off
   - 2-3 example messages that sound like you
   - Your default tone (warm, direct, professional, etc.)
   - Phrases you want to avoid
   - Your Anthropic API key

4. **Start rewriting**
   ```bash
   python rewrite.py
   ```

## Usage

### Interactive Mode (Default)
```bash
python rewrite.py
```
You'll be prompted to paste your draft, describe the situation, and choose options.

### Quick Mode
```bash
python rewrite.py --draft "Your email text here" --context "Following up on job application"
```

### Pipe Mode
```bash
cat draft.txt | python rewrite.py --context "Declining meeting request"
```

## Configuration

Your personal config lives in `.env` (gitignored). To update:

```bash
python setup.py --reconfigure
```

Or manually edit `.env`:
```
ANTHROPIC_API_KEY=your_key_here
USER_NAME=Guy
SIGN_OFF=Best,\nGuy
DEFAULT_TONE=warm and direct
AVOID_PHRASES=circle back,touch base,synergy
EXAMPLE_1=Hey! Just wanted to check in on...
EXAMPLE_2=Thanks for the heads up...
EXAMPLE_3=I appreciate you thinking of me...
```

## Examples

**Simple rewrite:**
```bash
$ python rewrite.py

Paste your draft: [paste your text]
What's the situation?: Following up on interview

[Claude rewrites in your style]
```

**Complex situation (multiple approaches):**
```bash
$ python rewrite.py --strategies

Paste your draft: [paste your text]
What's the situation?: Need to push back on deadline but maintain relationship

[Claude provides 2-3 different strategic approaches]
```

## Getting an API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API Keys
4. Create a new key
5. Paste it when prompted during setup

## Project Structure

```
email-responder/
├── README.md
├── requirements.txt
├── .gitignore
├── setup.py          # Setup wizard
├── rewrite.py        # Main CLI tool
├── config.py         # Config management
└── .env             # Your personal config (gitignored)
```

## Tips

- Keep your example messages authentic — the more "you" they sound, the better
- Update your config as your style evolves
- For high-stakes emails, use `--strategies` to see different approaches
- The tool is stateless — each rewrite is independent

## Troubleshooting

**"No API key found"**
- Run `python setup.py --reconfigure`
- Make sure `.env` exists and has `ANTHROPIC_API_KEY=...`

**"Module not found"**
- Run `pip install -r requirements.txt`

**"Rate limit exceeded"**
- You've hit Anthropic's API limits
- Wait a few minutes or upgrade your plan

## Privacy

- All config is stored locally in `.env`
- Nothing is sent anywhere except to Anthropic's API for rewriting
- Your API key and preferences never leave your machine

## License

MIT — use it however you want.
