#!/usr/bin/env python3
"""Test script to verify email responder setup."""

import os
import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from config import ENV_PATH, load_config, validate_config, save_env_var


def test_config_creation():
    """Test that we can create and read config."""
    print("Testing config creation...")
    
    # Create test config
    save_env_var('ANTHROPIC_API_KEY', 'test_key_123')
    save_env_var('USER_NAME', 'Test User')
    save_env_var('SIGN_OFF', 'Cheers,\\nTest')
    save_env_var('DEFAULT_TONE', 'casual')
    save_env_var('AVOID_PHRASES', 'synergy,circle back')
    save_env_var('EXAMPLE_1', 'Hey there! Just checking in.')
    save_env_var('EXAMPLE_2', 'Thanks for the update.')
    
    # Load and verify
    config = load_config()
    
    assert config['api_key'] == 'test_key_123', "API key not loaded"
    assert config['user_name'] == 'Test User', "User name not loaded"
    assert config['default_tone'] == 'casual', "Tone not loaded"
    assert len(config['avoid_phrases']) == 2, "Avoid phrases not loaded"
    assert len(config['examples']) == 2, "Examples not loaded"
    
    print("✓ Config creation and loading works\n")


def test_validation():
    """Test config validation."""
    print("Testing config validation...")
    
    is_valid, message = validate_config()
    assert is_valid, f"Validation failed: {message}"
    
    print("✓ Config validation works\n")


def test_system_prompt_generation():
    """Test that system prompt is generated correctly."""
    from config import get_system_prompt
    
    print("Testing system prompt generation...")
    
    config = load_config()
    prompt = get_system_prompt(config)
    
    assert 'Test User' in prompt, "User name not in prompt"
    assert 'casual' in prompt, "Tone not in prompt"
    assert 'synergy' in prompt, "Avoid phrases not in prompt"
    assert 'Hey there' in prompt, "Examples not in prompt"
    
    print("✓ System prompt generation works\n")
    print("Generated prompt preview:")
    print("-" * 60)
    print(prompt[:500] + "...\n")


def test_file_structure():
    """Test that all required files exist."""
    print("Testing file structure...")
    
    required_files = [
        'README.md',
        'requirements.txt',
        '.gitignore',
        'setup.py',
        'rewrite.py',
        'config.py',
        '.env.example'
    ]
    
    project_dir = Path(__file__).parent
    
    for filename in required_files:
        filepath = project_dir / filename
        assert filepath.exists(), f"Missing required file: {filename}"
    
    print("✓ All required files present\n")


def cleanup_test_env():
    """Remove test .env file."""
    if ENV_PATH.exists():
        ENV_PATH.unlink()
        print("✓ Cleaned up test environment\n")


def main():
    """Run all tests."""
    print("="*60)
    print("  Email Responder - Test Suite")
    print("="*60 + "\n")
    
    try:
        test_file_structure()
        test_config_creation()
        test_validation()
        test_system_prompt_generation()
        
        print("="*60)
        print("  All tests passed! ✓")
        print("="*60 + "\n")
        
        print("Next steps:")
        print("1. Run: python setup.py")
        print("2. Add your real API key and examples")
        print("3. Run: python rewrite.py\n")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {str(e)}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)
    finally:
        cleanup_test_env()


if __name__ == '__main__':
    main()
