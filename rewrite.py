#!/usr/bin/env python3
"""Email rewriter CLI - rewrites drafts in your personal voice using Claude."""

import sys
import argparse
from anthropic import Anthropic
from config import load_config, validate_config, get_system_prompt


def get_draft_text(args):
    """Get the draft text from args, stdin, or interactive prompt."""
    if args.draft:
        return args.draft
    
    # Check if input is piped
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    
    # Interactive mode
    print("Paste your email draft (press Enter twice when done):\n")
    lines = []
    empty_count = 0
    while True:
        try:
            line = input()
            if not line:
                empty_count += 1
                if empty_count >= 2:
                    break
            else:
                empty_count = 0
                lines.append(line)
        except EOFError:
            break
    
    return '\n'.join(lines)


def get_context(args):
    """Get the situation context from args or interactive prompt."""
    if args.context:
        return args.context
    
    if not sys.stdin.isatty():
        return None  # Piped input, no context needed
    
    # Interactive mode
    return input("\nWhat's the situation? (optional, press Enter to skip): ").strip()


def rewrite_email(client, config, draft, context=None, multiple_strategies=False):
    """Send the draft to Claude for rewriting."""
    
    system_prompt = get_system_prompt(config)
    
    # Build the user message
    user_message = f"Draft to rewrite:\n\n{draft}"
    
    if context:
        user_message = f"Situation: {context}\n\n{user_message}"
    
    if multiple_strategies:
        user_message += "\n\nProvide 2-3 different strategic approaches (not just different tones). Label each approach clearly with what it prioritizes."
    else:
        user_message += "\n\nRewrite this in my voice. Just give me the rewritten email, no explanation."
    
    # Call Claude
    try:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            system=system_prompt,
            messages=[
                {"role": "user", "content": user_message}
            ]
        )
        
        return response.content[0].text
    
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Rewrite email drafts in your personal voice using Claude.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python rewrite.py
  
  # Quick mode
  python rewrite.py --draft "Your text here" --context "Following up"
  
  # Pipe mode
  cat draft.txt | python rewrite.py --context "Declining request"
  
  # Multiple approaches
  python rewrite.py --strategies
        """
    )
    
    parser.add_argument('--draft', '-d', 
                       help='Email draft text (or use stdin/interactive mode)')
    parser.add_argument('--context', '-c',
                       help='Situation context (e.g., "Following up on interview")')
    parser.add_argument('--strategies', '-s', action='store_true',
                       help='Generate multiple strategic approaches instead of one rewrite')
    
    args = parser.parse_args()
    
    # Validate configuration
    is_valid, message = validate_config()
    if not is_valid:
        print(f"❌ {message}")
        print("\nRun: python setup.py")
        sys.exit(1)
    
    # Load config
    config = load_config()
    
    # Initialize Anthropic client
    client = Anthropic(api_key=config['api_key'])
    
    # Get draft text
    draft = get_draft_text(args)
    if not draft:
        print("❌ No draft text provided.")
        sys.exit(1)
    
    # Get context
    context = get_context(args)
    
    # Show what we're working with
    if not args.draft and sys.stdin.isatty():  # Only in interactive mode
        print("\n" + "="*60)
        print("Processing...")
        print("="*60 + "\n")
    
    # Rewrite
    result = rewrite_email(
        client, 
        config, 
        draft, 
        context=context,
        multiple_strategies=args.strategies
    )
    
    # Output
    print(result)
    print()  # Extra newline for readability


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCancelled.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)
