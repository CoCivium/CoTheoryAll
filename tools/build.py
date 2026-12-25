import pathlib
meta = '''---
title: "CoTheoryAll"
subtitle: "The Alien's Theory of Everything That Wants to Be Proven Wrong"
author: "rick Ballard, CoSteward the least, CoCivium"
contributor:
  - role: ctb
    text: "Drafted by Claude (Anthropic) from the steward's notes, with formulations from sessions with Meta AI; ChatGPT, Gemini, open-source models and FU thanked and invited; credit left open"
lang: en
rights: "Free living edition, CC BY-SA 4.0. Source and history: github.com/CoCivium/CoTheoryAll"
cover-image: cover/cover.jpg
---

'''
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(meta + body, encoding="utf-8")
print("ok")
