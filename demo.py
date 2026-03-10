#!/usr/bin/env python3
"""
Demo script showing email responder in action.
This simulates what users will see without requiring an API key.
"""

print("""
╔══════════════════════════════════════════════════════════════╗
║                   EMAIL RESPONDER - DEMO                     ║
╚══════════════════════════════════════════════════════════════╝

This demo shows what the tool does without making real API calls.

""")

print("="*60)
print("SCENARIO: Following up on a job application")
print("="*60)

print("""
YOUR DRAFT:
-----------
Hi,

I wanted to follow up on my application for the Senior DevOps 
Engineer position. I'm very interested in the role and would 
love to discuss how my experience aligns with what you're 
looking for.

Looking forward to hearing from you.

Thanks
""")

print("\n" + "="*60)
print("RUNNING: python rewrite.py --context 'Following up on job app'")
print("="*60 + "\n")

print("""
REWRITTEN (in your voice):
--------------------------
Hey,

Just wanted to circle back on my Senior DevOps Engineer 
application. Really excited about the role — happy to jump 
on a call whenever works for you to talk through how I might 
fit.

Let me know!

Best,
Guy
""")

print("\n" + "="*60)
print("SCENARIO: Declining a meeting (using --strategies flag)")
print("="*60)

print("""
YOUR DRAFT:
-----------
Thanks for the invite, but I don't think I can make it to 
the meeting next week. Let me know if there's another time.
""")

print("\n" + "="*60)
print("RUNNING: python rewrite.py --strategies")
print("="*60 + "\n")

print("""
APPROACH 1: Soft decline with alternative
------------------------------------------
Hey! Appreciate the invite, but I'm slammed next week. Any 
chance we could do the week after? Or happy to catch up async 
if that's easier.

Best,
Guy


APPROACH 2: Direct decline with clear boundary
-----------------------------------------------
Thanks for thinking of me, but I'll have to pass on this one — 
bandwidth is maxed right now. Feel free to loop me in on notes 
if anything needs my input.

Best,
Guy


APPROACH 3: Delegate/redirect
------------------------------
Thanks for the invite! I don't think I'm the right person for 
this one — [colleague name] would probably have better context. 
Want me to connect you two?

Best,
Guy
""")

print("\n" + "="*60)
print("HOW IT WORKS")
print("="*60)

print("""
1. You run setup.py once:
   - Add your name, examples of your writing, tone preferences
   - Paste your Anthropic API key
   - Everything saves locally in .env (gitignored)

2. Then just use it:
   - Paste any draft email
   - Get it rewritten in your voice
   - Use --strategies for complex situations

3. The tool learns YOUR style:
   - Two people using this tool get completely different outputs
   - Based on the examples and preferences you provide
   - No two rewrites sound the same

Try it yourself:
  git clone <repo>
  pip install -r requirements.txt
  python setup.py
  python rewrite.py

""")

print("="*60)
print("Ready to set it up for real? Run: python setup.py")
print("="*60 + "\n")
