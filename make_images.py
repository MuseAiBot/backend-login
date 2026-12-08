#!/usr/bin/env python3
"""Diagrams for MuseAiBot/backend-login. All labels verified from the repo:
client/src/App.tsx (ageConfirmed + termsAccepted gates, token in
localStorage, profile fields), package.json (React 19, Drizzle, bun),
server/src/schema.ts (users + sessions), drizzle/0003 (profile columns),
AGENTS.md (client/ + server/src/actions.ts + drizzle/ + app.db)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.expanduser("~/workspace/repo-diagrams/work/clone/backend-login/images")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"; PANEL = "#161b22"; TEXT = "#e6edf3"; MUTED = "#8b949e"
RED = "#f85149"; AMBER = "#d29922"; GREEN = "#3fb950"; BLUE = "#58a6ff"
VIOLET = "#7c5cfc"; PINK = "#f472b6"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG,
    "text.color": TEXT, "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": TEXT,
    "font.family": "DejaVu Sans",
})

def box(ax, x, y, w, h, color=PANEL, ec=MUTED):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.05",
                                facecolor=color, edgecolor=ec, linewidth=1.2))

def arrow(ax, x1, y1, x2, y2, color=BLUE):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=18, linewidth=2, color=color))

# ---------------------------------------------------------------- 1. login gate flow
fig, ax = plt.subplots(figsize=(10, 5.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.4); ax.axis("off")
ax.text(0.2, 5.1, "Login only — two gates before you get in", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.7, "Both gates must pass. The space does nothing else until they do.",
        fontsize=10.5, color=MUTED, va="top")
steps = [
    ("1", "Open the space", "Backend login space\nfor Muse AI", PANEL, MUTED),
    ("2", "Confirm 18+", "Age gate —\n18 or older", "#2a1215", RED),
    ("3", "Accept terms", "Terms gate —\nread, then accept", "#2a2113", AMBER),
    ("4", "Log in", "Token session,\nkept in the browser", "#12233d", BLUE),
    ("5", "Your profile", "Per-user custom\nprofile, editable", "#0f2417", GREEN),
]
x = 0.2
for n, title, desc, color, ec in steps:
    box(ax, x, 2.2, 1.8, 1.9, color=color, ec=ec)
    ax.add_patch(plt.Circle((x + 0.9, 3.75), 0.28, facecolor=ec, edgecolor="none"))
    ax.text(x + 0.9, 3.75, n, fontsize=13, fontweight="bold", color="white",
            ha="center", va="center")
    ax.text(x + 0.9, 3.3, title, fontsize=11, fontweight="bold", color=TEXT, ha="center", va="top")
    ax.text(x + 0.9, 2.9, desc, fontsize=9.5, color=MUTED, ha="center", va="top")
    if n != "5":
        arrow(ax, x + 1.85, 3.15, x + 2.0, 3.15)
    x += 1.95
ax.text(0.2, 1.6, "The rule in code: verified = ageConfirmed && termsAccepted.",
        fontsize=11.5, color=TEXT, va="top")
ax.text(0.2, 1.2, "No age confirmation or no terms acceptance means no login — there is no way around the gates.",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.65, "Sessions live in a sessions table; the token is stored in the browser, not in the URL.",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.15, "Part of the MuseAiBot / FEDPromptly ecosystem, built for Muse AI users.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/login-gate-flow.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 2. stack architecture
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.6); ax.axis("off")
ax.text(0.2, 5.3, "How the space is built", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.9, "TypeScript space: React client, server actions, Drizzle, SQLite.",
        fontsize=10.5, color=MUTED, va="top")
box(ax, 0.2, 3.3, 3.0, 1.3, color="#12233d", ec=BLUE)
ax.text(1.7, 4.4, "Client — React 19", fontsize=12, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(1.7, 4.0, "client/  •  React Query\nTailwind CSS  •  Zod", fontsize=10, color=MUTED, ha="center", va="top")
arrow(ax, 3.35, 3.95, 4.15, 3.95)
box(ax, 4.3, 3.3, 3.0, 1.3, color="#241a33", ec=VIOLET)
ax.text(5.8, 4.4, "Server actions", fontsize=12, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(5.8, 4.0, "server/src/actions.ts\nbuilt with bun", fontsize=10, color=MUTED, ha="center", va="top")
arrow(ax, 7.45, 3.95, 8.25, 3.95)
box(ax, 8.4, 3.3, 1.4, 1.3, color="#1f2a1a", ec=GREEN)
ax.text(9.1, 4.4, "Drizzle", fontsize=12, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(9.1, 4.0, "ORM", fontsize=10, color=MUTED, ha="center", va="top")
box(ax, 0.2, 1.35, 9.6, 1.55, color=PANEL, ec=MUTED)
ax.text(0.45, 2.65, "SQLite — app.db", fontsize=12, fontweight="bold", color=TEXT, va="top")
ax.text(0.45, 2.25, "users table — login + custom profile fields (display name, bio, location, website,",
        fontsize=10.5, color=TEXT, va="top")
ax.text(0.45, 1.9, "avatar color, avatar emoji, cover style)     •     sessions table — login tokens",
        fontsize=10.5, color=TEXT, va="top")
ax.text(0.45, 1.55, "Schema: server/src/schema.ts  •  Migrations: drizzle/0001–0003",
        fontsize=10, color=MUTED, va="top")
ax.text(0.2, 0.85, "Build: bun run build  —  server actions first, then the client bundle.",
        fontsize=11, color=TEXT, va="top")
ax.text(0.2, 0.45, "Quick start: git clone, npm install. Runtime: bun 1.3.10.",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.05, "No other pages, no other features — login only, by design.", fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/stack-architecture.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 3. profile fields
fig, ax = plt.subplots(figsize=(10, 5.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.4); ax.axis("off")
ax.text(0.2, 5.1, "Your profile — custom, per user", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.7, "Every field below is a real column on the users table (drizzle/0003).",
        fontsize=10.5, color=MUTED, va="top")
fields = [
    ("Display name", "shown to others", VIOLET),
    ("Bio", "a few words about you", BLUE),
    ("Location", "where you are", GREEN),
    ("Website", "your link", AMBER),
    ("Avatar color", "default: violet", PINK),
    ("Avatar emoji", "your pick", RED),
    ("Cover style", "default: aurora", BLUE),
]
x = 0.2
y = 4.15
for i, (name, desc, color) in enumerate(fields):
    box(ax, x, y - 0.55, 3.05, 0.75, color=PANEL, ec=color)
    ax.text(x + 0.25, y - 0.08, name, fontsize=11.5, fontweight="bold", color=TEXT, va="top")
    ax.text(x + 0.25, y - 0.38, desc, fontsize=9.5, color=MUTED, va="top")
    if i % 3 == 2:
        x = 0.2; y -= 1.0
    else:
        x += 3.3
ax.text(0.2, 0.95, "Edit any field after login; the profile saves to your own user row.",
        fontsize=11, color=TEXT, va="top")
ax.text(0.2, 0.55, "Nothing here is public by default — this is a login space, not a social feed.",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.15, "Defaults: avatar color violet, cover style aurora — change them any time.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/profile-fields.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("wrote:", sorted(os.listdir(OUT)))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
