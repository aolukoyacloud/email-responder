#!/usr/bin/env python3
"""Setup wizard for email responder configuration."""

import sys
from pathlib import Path
from config import ENV_PATH, save_env_var


def print_header(text):
    """Print a section header."""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def get_input(prompt, default=None, multiline=False):
    """Get user input with optional default and multiline support."""
    if default:
        prompt = f"{prompt} [{default}]: "
    else:
        prompt = f"{prompt}: "
    
    if multiline:
        print(prompt)
        print("(Paste your text, then press Enter twice to finish)")
        lines = []
        empty_count = 0
        while True:
            line = input()
            if not line:
                empty_count += 1
                if empty_count >= 2:
                    break
            else:
                empty_count = 0
                lines.append(line)
        return '\n'.join(lines)
    else:
        response = input(prompt).strip()
        return response if response else default


def run_setup(reconfigure=False):
    """Run the interactive setup wizard."""
    
    print_header("Email Responder Setup")
    
    if reconfigure and ENV_PATH.exists():
        print("⚠️  This will overwrite your existing configuration.")
        confirm = input("Continue? (y/n): ").lower()
        if confirm != 'y':
            print("Setup cancelled.")
            return
    
    print("Let's personalize this tool for you.\n")
    
    # 1. Name and sign-off
    print_header("1. Basic Info")
    name = get_input("What's your name?", "User")
    sign_off = get_input("How do you usually sign off emails?", f"Best,\n{name}")
    
    save_env_var('USER_NAME', name)
    save_env_var('SIGN_OFF', sign_off)
    
    # 2. Example messages
    print_header("2. Writing Samples")
    print("Paste 2-3 example messages that sound like you.")
    print("These help Claude learn your natural voice.\n")
    
    examples = []
    for i in range(1, 4):
        print(f"\n--- Example {i} ---")
        example = get_input(f"Example {i} (or press Enter to skip)", multiline=True)
        if example:
            examples.append(example)
            save_env_var(f'EXAMPLE_{i}', example)
    
    if not examples:
        print("\n⚠️  No examples provided. Using generic defaults.")
        print("You can add examples later by running: python setup.py --reconfigure")
    
    # 3. Default tone
    print_header("3. Communication Style")
    print("Examples: warm, direct, professional, casual, warm and direct")
    tone = get_input("What's your default tone?", "warm and direct")
    save_env_var('DEFAULT_TONE', tone)
    
    # 4. Phrases to avoid
    print_header("4. Phrase Blacklist")
    print("Any corporate jargon or phrases you hate?")
    print("(Comma-separated, e.g.: circle back, touch base, synergy)\n")
    avoid = get_input("Phrases to avoid", "circle back, touch base")
    save_env_var('AVOID_PHRASES', avoid)
    
    # 5. API Key
    print_header("5. Anthropic API Key")
    print("Get your API key from: https://console.anthropic.com/")
    print("Your key will be stored locally in .env (gitignored)\n")
    
    api_key = get_input("Paste your Anthropic API key")
    if not api_key:
        print("\n⚠️  No API key provided. You'll need to add it manually to .env")
        print("Add this line to .env:")
        print("ANTHROPIC_API_KEY=your_key_here")
    else:
        save_env_var('ANTHROPIC_API_KEY', api_key)
    
    # Done
    print_header("Setup Complete!")
    print(f"✓ Configuration saved to {ENV_PATH}")
    print(f"✓ Your settings are gitignored and stay on your machine")
    print(f"\nReady to use! Run: python rewrite.py")
    print(f"\nTo reconfigure later: python setup.py --reconfigure\n")


if __name__ == '__main__':
    reconfigure = '--reconfigure' in sys.argv
    
    if not reconfigure and ENV_PATH.exists():
        print(f"Configuration already exists at {ENV_PATH}")
        print("To reconfigure, run: python setup.py --reconfigure")
        sys.exit(0)
    
    try:
        run_setup(reconfigure)
    except KeyboardInterrupt:
        print("\n\nSetup cancelled.")
        sys.exit(1)
