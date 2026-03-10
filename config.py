"""Configuration management for email responder."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the script's directory
ENV_PATH = Path(__file__).parent / '.env'


def load_config():
    """Load configuration from .env file."""
    load_dotenv(ENV_PATH)
    
    config = {
        'api_key': os.getenv('ANTHROPIC_API_KEY'),
        'user_name': os.getenv('USER_NAME', 'User'),
        'sign_off': os.getenv('SIGN_OFF', 'Best').replace('\\n', '\n'),
        'default_tone': os.getenv('DEFAULT_TONE', 'professional'),
        'avoid_phrases': [p.strip() for p in os.getenv('AVOID_PHRASES', '').split(',') if p.strip()],
        'examples': []
    }
    
    # Load example messages
    for i in range(1, 6):  # Support up to 5 examples
        example = os.getenv(f'EXAMPLE_{i}')
        if example:
            config['examples'].append(example.replace('\\n', '\n'))
    
    return config


def validate_config():
    """Check if configuration is complete."""
    config = load_config()
    
    if not config['api_key']:
        return False, "No API key found. Run 'python setup.py' to configure."
    
    if not config['examples']:
        return False, "No example messages found. Run 'python setup.py' to configure."
    
    return True, "Configuration OK"


def get_system_prompt(config):
    """Build the system prompt from user configuration."""
    
    examples_text = "\n\n".join([
        f"Example {i+1}:\n{ex}" 
        for i, ex in enumerate(config['examples'])
    ])
    
    avoid_text = ""
    if config['avoid_phrases']:
        phrases_list = ", ".join([f'"{p}"' for p in config['avoid_phrases']])
        avoid_text = f"\n\nPhrases to NEVER use: {phrases_list}"
    
    return f"""You are a personal email rewriter for {config['user_name']}.

Your job: Take email drafts and rewrite them to match {config['user_name']}'s authentic voice and style.

{config['user_name']}'s communication style (learn from these examples):

{examples_text}

Default tone: {config['default_tone']}
{avoid_text}

Key principles:
- Write like {config['user_name']} would actually write
- Keep the warmth and directness from the examples
- No corporate jargon or filler language
- Get to the point without being cold
- Use {config['user_name']}'s natural phrasing patterns
- Sign off with: {config['sign_off']}

When asked for multiple approaches, provide 2-3 distinct strategies that prioritize different outcomes (not just different tones). Label each clearly."""


def save_env_var(key, value):
    """Save or update a single environment variable in .env file."""
    # Escape newlines for storage
    value = str(value).replace('\n', '\\n')
    
    # Read existing content
    lines = []
    if ENV_PATH.exists():
        with open(ENV_PATH, 'r') as f:
            lines = f.readlines()
    
    # Update or append the key
    key_found = False
    for i, line in enumerate(lines):
        if line.startswith(f'{key}='):
            lines[i] = f'{key}={value}\n'
            key_found = True
            break
    
    if not key_found:
        lines.append(f'{key}={value}\n')
    
    # Write back
    with open(ENV_PATH, 'w') as f:
        f.writelines(lines)
