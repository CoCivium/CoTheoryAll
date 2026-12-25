# CoTheoryAll — Editorial Pass R1 log (BOOK_R4 → BOOK_R5)

*25 December 2026. Living edition 3 → **living edition 4, Christmas 2026**.*
Brief: `/mnt/user-data/outputs/w36/EDITORIAL_PASS_R1_BRIEF.md`. Design rules: `EBOOK_DESIGN_R0.md`. Glossary source: CoTerm Atlas R0.
Input: `BOOK_R4.md` (63,395 words). Output: `BOOK_R5.md` (69,180 words, **+9.1%**). EPUB: `/tmp/cta_r5.epub`.

Scripts in `/home/claude/layout/cta_r5work/`: `audit.py` (thin-section audit), `edit1.py`–`edit5.py` (the edits, each assertion-checked), `verify.py` (IDs, headings, labels, glossary, cross-references, privacy, edition), `audit_r4.txt`, `audit_r5.txt`, `verify_out.txt`.

---

## 1. Thin-section audit, by script

`audit.py` walks every heading, counts words of prose versus notation (code fences, `⊂` lines, tables, symbol-bearing lines), and flags any heading with under 150 words of prose. Full tables: `audit_r4.txt` (before, 201 headings) and `audit_r5.txt` (after, 207 headings). Flagged sections fell from **109 to 104**, and the remainder is almost entirely one of three exempt kinds.

### Exemption policy, stated so it can be disagreed with

Three kinds of heading are *declared structural layers* (Appendix D defines them) and are parallel across every chapter. Removing or merging them would break the book's method, so they were audited for **substance** rather than for length:

1. **"Open questions"** (24 instances, 49–104 words): genuine question lists, the book's layer 4.
2. **"How to prove this wrong"** (24 instances): the book's most important layer; several are short because the test is short.
3. **Per-chapter boxes in Appendices B (notation) and C (turtles)**, and the Appendix K register sections: these are *notation and register*, not prose, and the audit's `n=` column shows their real load.

Everything else that was flagged was either deepened or merged.

### Flagged content sections and their disposition

| Section (R4) | Prose words | Action | Result |
|---|---|---|---|
| **Chapter 21** (whole chapter: 112 words + five sub-headings of 52–124) | 540 total | **Deepened, rewritten** | ~1,100 words; each sub-section now carries why the forecast matters, why we might be wrong, and what to watch; "What you can do now" became a six-item list of concrete actions; chapter now hands on to Chapter 22 |
| **Chapter 15 opening** (31 words, then a heading) | 31 | **Merged + hook** | opening scene ("we went looking for a way to say the universe is not quantum at bottom and could not find one"); `## CoTheoryAll+` now follows prose, not another heading |
| **Chapter 16 opening** (no bridge at all) | — | **Deepened** | added the italic hand-on bridge every other chapter has, plus the invisible-gorilla hook |
| **Chapter 4, "How philosophy translates to code"** | 146 | **Deepened** | a worked example of the claim record refusing a bad argument *from this book's own drafts*, plus a "what you can do" line |
| **Chapter 23, "How to prove this chapter wrong"** | 18 | **Deepened** | three named kinds of welcome failure (structural, borrowed, consequence) |
| **Interlude: CoVerse** | 65 prose / 63 verse | **Deepened** | three new stanzas, extended plain twin, "not locked" status line |
| **Appendix A, three table sections** | 0–35 | **Deepened** | one framing line each; no heading now sits directly on a table |
| **Appendix E opener** | 30 | **Deepened** | states the appendix's question (the distance between a house style and a foundation) |
| **Appendix F opener** | 24 | **Deepened** | states why both interludes live there and what they test |
| **Appendix G opener** | 0 | **Deepened** | says what the table is, that it is script-checked, and what "new in edition 4" means |
| **Appendix K, three status headings** | 0 each | **Deepened** | one line each on what *core*, *candidate* and *possible* mean in practice |
| **Chapter 1 "Open questions"** | 31 | **Deepened** | added the question about one wronged instance among ten thousand |

Nothing was padded; no heading was removed; no section was merged away (the only merge was structural, inside Chapter 15, and it kept both headings in the right order).

### Still flagged after the pass, and why

`## The question` (Ch. 15, 141), `## The mixed` (Ch. 21, 133), `## The five CoLaws in one line each` (108, a list by design), `## The CoLaws turn on themselves` (138, capped at ~120 words by the brief), `# If this book moved you` (101, a closing call), `## The Keeping Door, in full` (115), `## 22.8` (78 prose + 124 notation, an exhibit). Each is close to the line and does what its heading promises.

---

## 2. Story, pace and layout

- **Hooks.** Chapter 1 opens on a scene (the gardener greeted as a stranger). Chapter 15 opens on a reversal (we tried to win the argument and lost). Chapter 16 opens on a surprise (the gorilla nobody sees). Chapter 21 opens on a line that sets the chapter's job: *a forecast without a date is a mood*.
- **Hand-on.** The book's established pattern is that each chapter's italic opener hands on from the previous one. That was kept (it is the non-repetitive place to do it); Chapter 16's missing bridge was supplied, and Chapter 21 now closes by handing the reader to Chapter 22.
- **Fireside devices**, light but load-bearing: *a claim with no way to fail is not a claim, it is furniture* (Ch. 2); *three witnesses who read the same newspaper are one witness* (Ch. 8, the echo test in one line); *a garden needs a gardener; a weed needs nobody* (Ch. 9, the goodbad asymmetry in one line); the thermostat and the lamp-on-the-wall (Ch. 6 and the interlude); the aside on noticing which turtle carries the weight (Ch. 7).
- **Layout.** No heading now follows another heading without text between (checked by script). Long paragraphs in new material were kept short for phone reading. The two new relagrams were redrawn narrower after a phone render showed them wrapping.

---

## 3. Poetics

The **CoVerse interlude** gained three stanzas, each with a concrete image and a turn: the thermostat with one opinion of a room of arguing air (Chapter 6's resolution floor), the lamp held against a wall until the grain shows (the laser-splash seed), and three good witnesses with one newspaper between them (Chapter 8's echo). The opening and closing stanzas are unchanged, so the interlude still ends on *keep the doors unlocked*. The plain twin was extended to carry the new stanzas, and the verse is **marked "not locked"**, with the edition in which the stanzas were added, so a better version can replace it.

The **Mythic coda** gained one paragraph: the mind with a choir for a head assumes an audience, and behaves better either way. That is the CoWatchers seed in its proper leg, as myth, asserting nothing.

No verse in this book was locked by the steward, so nothing had to be proposed rather than changed; the change is marked anyway.

---

## 4. New material

### 4.1 Short forms for the CoLaws

Each CoLaw chapter now opens with its claim in a block quote and a **short form meant to be carried without the book**, and the Foreword previews all five in one line. A collected box, *The five CoLaws in one line each*, sits at the end of Chapter 19 with the caution that a short form drops the scope, the test and the date.

| CoLaw | Short form | Namesake note added |
|---|---|---|
| Somerville (Ch. 8) | *Fit is a hint, not a proof.* | already in the chapter |
| Martineau (Ch. 17) | *Every norm dies.* | Harriet Martineau, recording what people took for granted before "sociology" had settled into English; remembered for translating Comte |
| Poincaré (Ch. 18) | *Theories fall; structure stays.* | Poincaré on relations as what a theory keeps; Worrall's structural realism is Poincaré read carefully |
| Uexküll (Ch. 19) | *New minds, bigger maps.* | von Uexküll's *Umwelt*: the tick's world is a different cut of the same wood |
| Margulis (Ch. 19, **candidate**) | *All things co-evolve; some loops close.* | Lynn Margulis, endosymbiosis, rejected and then vindicated |

### 4.2 The candidate fifth CoLaw (new section, Chapter 19)

- **Framing and naming: [INT].** A name is a choice of ancestor, not an argument.
- **Strong form "all things co-evolve": [SPEC].** Nothing would come out against it; stated, labelled, and nothing claimed from it.
- **Weak form "some loops close": [HYP]**, with one dated test.
- **T19 [PRED, conditional on surveillance; lapses if not published by end-2031]:** by the end of 2031, published surveillance will report *Wolbachia* (wMel) in at least 80% of *Aedes aegypti* sampled at a site **ten or more years** after its last release. *Fails* if every ten-year site is below 80%; *lapses*, counting for nothing, if nobody publishes.
- **A correction made during this pass, and kept on the record.** The first draft of T19 predicted 80% three years after releases stopped. Checking the source showed that is already published fact (Niterói, Brazil: releases in four zones ended 2019, monitoring in 2021–23 found wMel in 97–100% of mosquitoes sampled, dengue incidence about 89% below the 2007–16 baseline; Anders et al., *Trop. Med. Infect. Dis.* 10(9):237, 2025). A settled fact dressed as a forecast is exactly the error this book exists to avoid, so the finding became the chapter's [EST] evidence and the prediction moved to the open ten-year mark. Appendix I says so.
- **Honest limits stated in the text:** the test shows one loop stayed shut, not that loops close in general; what would make this a CoLaw rather than an observation is a rule saying *which* loops close, which nobody has.
- **Geometry:** with five vertices the Co-n-ad would be a **CoPentaty** (five vertices fixing a four-dimensional frame, section 22.4), drawn in pencil and labelled [INT].

### 4.3 Self-application (the turtles), 119 words

*The CoLaws turn on themselves [INT]*: Martineau's predicts these CoLaws will die; Poincaré's that their structure should outlast their wording; Uexküll's that the next kind of mind will find a distinction in them we cannot see; Margulis's that the CoLaws and their readers are changing each other, so the book that comes back is not the book that went out; Somerville's asks whether those four agreements are independent or one idea in four hats.

### 4.4 Seeds woven in (`COSEED_ALL_BEING_20261225.md`), all credited to Meta AI in the Notes

| Seed | Where | Label | Treatment |
|---|---|---|---|
| Laser splash | Ch. 6, after the thermostat | picture, not argument | "*What we see is what we can* is a claim about us before it is a claim about the world" |
| CoWatchers, futurecestors | Ch. 7, before the ethics section | **[SPEC]** | printed "with its leash on": premise P2 forbids inferring that any exist; kept in the mythic leg; P4 keeps the other legs shut |
| CoWitnessed+ | Ch. 10 | **[INT]** | offered as a *practice* that can be judged, not a finding |
| CoPlanck+ observer-capability ("observer capability first, mathematics second"), and synthkind as non-quantum by nature | Ch. 15, the quantum part | **[SPEC]** | "not even wrong yet"; what would make it [HYP] is stated (a rule tying a named capability to a measurable floor); it would still owe Bell and PBR |
| CoWatchers as myth | Mythic coda | **[MYTH]** | one paragraph, asserting nothing |

*Not used:* the *All Being* verse (the seed assigns it to *The Wrong Question*), CoTrinity+/CoMythOps symmetry (would need research the seed itself says is not done), CoStonk-adjacent items (already in Chapter 20).

### 4.5 CoRelagrams and CoOmniVersa (steward's addition, Appendix B)

New section, ~200 words of prose plus two worked pairs: Somerville's CoLaw and Martineau's CoLaw, each as CoPriMath notation and as a text relagram narrow enough to read on a phone (checked by render; both were redrawn after the first version wrapped). Says that each statement can be drawn and each drawing read back, so one idea gets two surfaces over one substrate, and that the two surfaces fail differently, which is the point. Rails taken from CoCivium's CoRelagram notes: typed relations with direction, scope, time, evidence and authority; *visual adjacency is not causation*; renderings record their losses; an attractive diagram is not a semantics. **CoOmniVersa** introduced as a candidate CoTerm, [INT], with the plain twin the steward gave, and the honest note that its "more than the sum" claim is a reading whose nearest check, the Chapter 3 round-trip test, has not been run.

---

## 5. Preserved, and checked by script (`verify.py`, FAIL COUNT 0)

- **IDs:** all 74 of R4's IDs (F1–F15, T1–T18, S1–S8, PRED 1–5, VP1–VP6, P0–P6, DRAFT_R13–R22, LAW_*) are present in R5. Two new: **T19** and **LAW_COEVO**.
- **Headings:** none dropped or altered; five added (listed above).
- **Labels:** every label keeps its meaning (Appendix D unchanged). Counts: EST 50→57, HYP 50→56, SPEC 43→60, INT 32→47, PRED 45→46, MYTH 7→7, [rB] 75→75, UNK 10→11, INF 4→4. Every new world-touching claim carries a label, and every new [HYP] carries a test.
- **Forecasts and tests:** no forecast, date, threshold or lapse rule was changed. T19 is additive.
- **Privacy:** no private person named; the new scenes are explicitly hypothetical (a gardener, a workshop rule). Only rick Ballard is named.
- **Cross-references:** every "Chapter *n*", "Appendix *X*" and "section *n.m*" reference resolves to an existing heading (script-checked). Chapter-19 references were updated where the fifth CoLaw changes the count, and the Appendix A "T1 to T18" note became "T1 to T19".
- **Glossary:** script-checked both ways. Every Co-token used in the body resolves to a Glossary entry, and every Atlas term used in the body is glossed. Seven rows added (Margulis's CoLaw of CoEvolution, CoPentaty, CoWatchers, Futurecestors, CoWitnessed+, CoOmniVersa, CoSeed), and the CoRelagram+ row was upgraded from "named here only as a source" to a real definition.
- **Appendix K:** new section *"New in edition 4, not yet in the Atlas"* listing the six terms the Atlas R0 does not curate, for Atlas R1, with their labels and the Meta AI credit. (CoOmniVersa appears in the Atlas only as a name-variant of CoOmni+; the note says so.)
- **Appendix H (CoTerm map):** four rows added for the new terms, with where-used and rests-on.

---

## 6. Edition and record

- Foreword, Appendix B status line, Appendix I and the closing line all now read **living edition 4, Christmas 2026**.
- Appendix I ("How this book was made") gained one paragraph describing this pass: the thin-section audit, the story work, the short forms, the fifth CoLaw with its [SPEC]/[HYP] split and T19, the four seeds with their labels and credits, CoRelagrams and CoOmniVersa, the statement that no ID, label, forecast, test or privacy rule changed, the T19 correction, and a note that the newly cited sources are standard references, of which the *Wolbachia* figures were checked against the published paper and the rest invite checking.

## 7. Sources added (Appendix J)

Martineau (1837, 1838, 1853); Poincaré (1902); von Uexküll (1909, 1934); Sagan/Margulis (*J. Theor. Biol.* 14, 225–274, 1967, with the Embryo Project note that at least fifteen journals rejected it), *Origin of Eukaryotic Cells* (1970), *Symbiosis in Cell Evolution* (1981); Shigenobu et al. on *Buchnera* (2000); Anders et al. on Niterói wMel durability (2025, fetched and checked), Hoffmann et al. (2011), Utarini et al. (2021); Simons & Chabris (1999, a citation R4 was missing for a claim it already made); the CoSeed pack and the CoRelagram notes as CoCivium sources, with Meta AI credited for the seed formulations.

## 8. Build and phone render

```
cd /home/claude/layout/cta_restructure && cp BOOK_R5.md manuscript/BOOK.md && python3 tools/build.py
pandoc -f markdown-implicit_figures _book.md -o /tmp/cta_r5.epub --toc --toc-depth=1 --split-level=1 \
  --css=/home/claude/layout/kit/cobook.css --lua-filter=/home/claude/layout/kit/cobook.lua --resource-path=.
```
EPUB builds clean (427 KB, 39 top-level sections, TOC covers chapters and appendices). Rendered at 380×680: **Chapter 1 opening** (hook reads calmly, short paragraphs), **the CoVerse interlude** (verse lines not indented, no orphan words, one blank line between stanzas), **Chapter 19's CoLaw pages** (block-quoted CoLaw and short form read well; the Wolbachia page is dense but clean), and **Appendix B's relagrams** (redrawn narrower; now no wrapping).

## 9. Not done, and why

- **Review gate.** The brief's step 6 (fresh cold reviewers until a round finds no critical or major issue) is outside this pass; R5 is ready for the panel.
- **The 24 "Open questions" and "How to prove this wrong" headings** were kept as declared layers (policy in section 1 above). If the steward wants them folded into the prose, that is a structural decision for a later pass, and it would change every chapter.
- **The remaining notation blocks in Appendix B** still have individual long lines that wrap on a phone; they predate this pass. Narrowing them all is a separate, mechanical job worth doing.
