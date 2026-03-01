#!/usr/bin/env python3
"""X-Men List Builder - Maximum Effort Edition 💀"""

# X-Men roster with roles
XMEN_DATA = [
    ("Gambit", "Orchestrator", "🃏"),
    ("Storm", "Orchestrator", "⚡"),
    ("Rogue", "Orchestrator", "💚"),
    ("Beast", "Researcher", "🔬"),
    ("Nightcrawler", "Researcher", "💨"),
    ("Wolverine", "Coder", "🐺"),
    ("Colossus", "Coder", "🦾"),
    ("Deadpool", "Coder", "💀"),
    ("Magneto", "Validator", "🧲"),
    ("Professor X", "Validator", "🧠"),
    ("Jean Grey", "Validator", "🔥"),
    ("Cyclops", "Specialist", "👁️"),
    ("Forge", "Engineer", "🛠️"),
]

def build_xmen_list():
    """Build the X-Men roster using a loop."""
    xmen = []
    for name, role, emoji in XMEN_DATA:
        xmen.append({
            "name": name,
            "role": role,
            "emoji": emoji
        })
    return xmen

def display_roster(xmen, role_filter=None):
    """Display the X-Men roster."""
    print("\n🦸 X-MEN ROSTER 🦸\n")
    print("-" * 40)
    for member in xmen:
        if role_filter and member["role"] != role_filter:
            continue
        print(f"{member['emoji']} {member['name']:15} | {member['role']}")
    print("-" * 40)
    print(f"Total: {len([m for m in xmen if not role_filter or m['role'] == role_filter])} members")

def get_by_role(xmen, role):
    """Filter X-Men by role."""
    return [m for m in xmen if m["role"] == role]

if __name__ == "__main__":
    import sys
    roster = build_xmen_list()
    
    if len(sys.argv) > 1:
        role = sys.argv[1]
        display_roster(roster, role)
    else:
        display_roster(roster)
