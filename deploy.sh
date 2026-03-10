#!/bin/bash
# Quick deploy script for email-responder
# Usage: ./deploy.sh yourusername

if [ -z "$1" ]; then
    echo "Usage: ./deploy.sh YOUR_GITHUB_USERNAME"
    echo "Example: ./deploy.sh guy-tech"
    exit 1
fi

USERNAME=$1
REPO_URL="https://github.com/$USERNAME/email-responder.git"

echo "================================"
echo "Deploying to: $REPO_URL"
echo "================================"
echo ""
echo "Make sure you've already created the repo on GitHub!"
echo "Go to: https://github.com/new"
echo "Name: email-responder"
echo "Keep it blank (no README/license)"
echo ""
read -p "Press Enter when ready to continue..."

# Initialize and push
git init
git add .
git commit -m "Initial commit: Email responder CLI with personalized rewriting"
git remote add origin "$REPO_URL"
git branch -M main
git push -u origin main

echo ""
echo "================================"
echo "✓ Deployed successfully!"
echo "================================"
echo ""
echo "Your repo: https://github.com/$USERNAME/email-responder"
echo ""
echo "Next steps:"
echo "1. Update README.md and QUICKSTART.md with actual clone URL"
echo "2. Add repo description and topics on GitHub"
echo "3. Test: git clone $REPO_URL"
echo ""
