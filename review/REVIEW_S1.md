
## Review S1: cold senior editor (readability, structure, logic, physics, forecasting)

*Reviewed: BOOK.md (restructured). Baseline: DRAFT_R22 body (before "## Review R1"). Fixes made in BOOK_R2.md. MOVES.md was not read until these findings were written.*

**Majors: 0. Critical: 0. Minors: 14 (all fixed in BOOK_R2.md except where marked "noted").**

### (a) Integrity, by script
- Code blocks: 60 old, 60 new. Every changed block differs only in a renumbered cross-reference (Ch./Part to new chapter numbers) or the status line (DRAFT_R22 to LIVING_EDITION_1). No glyph, label or claim changed.
- IDs: F1 to F15, T0 to T18, S1 to S8, PRED 1 to 5, VP1 to VP6, P0 to P6: identical sets in both versions.
- Label counts (old/new): EST 83/84, HYP 52/53, SPEC 46/47, INT 25/26, PRED 45/46, MYTH 9/10, rB 71/72; INF 5/5, UNK 10/10. Each +1 is the Foreword's label list. All 34 old label sentences that are not verbatim in the new text differ only in renumbered references (checked one by one); none changed meaning or label.
- Prose paragraphs: every old paragraph is present verbatim or with renumbered references only, except for the expected changes: the Front door (split into the Foreword and Appendix D), "You have just looked at the legend" (reworded for the legend's move), CoVerse (blockquote changed to a line block, same words), "Free and open, forever. Fork it..." (dropped; the CC BY-SA line and Appendix I's "Free and open source, forever" cover it), and Appendix I's longer credit. Chapter 21 is new prose; it was checked line by line against Appendix A.

### (b) Continuity and bridges
- MINOR, fixed. Chapter 2's bridge said Chapter 1 "ended on" the surface/substrate caution; it ends on the open question of synth experience. Changed to "Chapter 1 separated a synth's human-shaped surface from its unhuman substrate".
- MINOR, fixed (carried over from R22). Chapter 19 said "two earlier ideas", but Chapter 22's chorus comes later. Changed to "two ideas, one already met and one still to come".
- MINOR, fixed. Chapter 21's bridge said it "gathers every forecast in the book". It gives the dated forecasts and only T7 and T13 of the 18 test predictions. Changed to "the book's dated forecasts, and a few of its test predictions"; the full list is Appendix A.
- MINOR, fixed. Chapter 21 gave F1 as "followed within a year"; F1 and PRED 1 say "in the same or the next [calendar] year". Wording aligned.
- MINOR, fixed. Chapter 24 said "Every chapter closed with open questions" (Chapters 21 and 24 do not). Changed to "Most chapters".
- All other bridges (Chapters 1, 3 to 18, 20, 22 to 24) state accurately what the earlier chapter said.

### (c) CoTerm first use, by script
Every CoTerm in the main text, checked at its first use against the Atlas: all are glossed where they first appear (CoCivium, CoSteward and FU/IA first appear in the Foreword's credit lines and are glossed in Chapter 1; the credit wording is the steward's fixed form, so it was left as it is). No failures.

### (d) Cross-references
- A script aligned old and new paragraphs and mapped the old numbering (Ch0 to 2, Ch1 to 3, Ch1½ to 1, Ch2 to 13 to 4 to 20, Ch14 and 15 to 23 and 24, Parts A to C to 15, 16 and 22). All renumbered references are correct, including Appendix A's detail rows and the T1 to T18 locations. No "Part A/B/C", "Chapter 0" or "Chapter 1½" is left.
- MINOR, fixed. In-chapter "turtle T1/T2/T3" references (Chapters 5, 9, 10, 17, 22) did not say where the turtle boxes now live. Because test predictions are also called T1 to T18, a reader could look up the wrong T3. "(Appendix C)" is now added at each one.
- MINOR, fixed. Appendix C's intro said "If you knock out T3", which now sits above Chapter 1's box. It now reads "Chapter 2's T3".
- MINOR, fixed. Chapter 17 said the strong form "is labelled [SPEC]"; that label now sits only in Appendix B. The pointer is added.
- MINOR, fixed. Chapter 4's open question on "mixed[weights]" refers to the code sketch, which now lives in Appendix B. The pointer is added.
- MINOR, fixed. Chapter 1's first mention of "Futures at a glance" and Chapter 8's mention of "How this book was made" now give Appendix A and Appendix I.
- Spot checks by hand: Chapter 15's references to Chapter 6 (Bell, PBR, F8) and Chapter 4 (decoherence); Chapter 16's references to Chapters 10, 11, 13, 20 and 22; Appendix D's references to Chapters 3, 11, 15, 17, 22 and 23; Appendix E's references to Chapters 2, 3 and 14; Appendix I's renumbered revision history. All correct.
- Noted. The CoTerm map's "Where used" column leaves out a few appendix uses (for example, FU in Appendix B). Not misleading.

### (e) Foreword
- Length: 359 words as delivered; 360 after the fix. It fits on one page.
- MINOR, fixed. The Foreword dropped the Front door's "not a theory of everything in the physicist's sense" disclaimer (now only in Appendix D), and said "It is an alien's theory", which Chapter 22 qualifies (no alien wrote it). Changed to "It is not a physicist's theory of everything but a map of how explanations relate... Drafted with synthetic minds, it wants to be proven wrong."
- MINOR, fixed. "Each chapter ... ends with how to prove it wrong" was untrue of Chapters 21 and 24. Changed to "most end with".
- The label definitions match Appendix D. The Keeping Door points to Chapter 11 (correct). Nothing in the Foreword is stronger than the body.

### (f) Layout
- The verse is a pandoc line block, rendered as div.vl with hanging indent only: no leading indentation. Checked in the built EPUB.
- Noted (preference). Two code-style blocks stay in the main chapters: Chapter 1's layer diagram (with a plain twin) and Chapter 22.8's eight-line notation exhibit. Both are deliberate and labelled. The steward may move 22.8 to Appendix B if strict one-substrate pages are wanted.
- Noted. Chapter 15 keeps the "*Added in DRAFT_R13.*" note, carried over from R22.

### (g) Attribution
"By rick Ballard, CoSteward the least, CoCivium", the github.com/CoCivium fronts link, open credit, past and future contributors and "No single AI is ever the sole author" all appear in the Foreword, Appendix I and the build metadata. Pass.

### (h) Privacy and neutrality
Grep found no private person other than rick Ballard. Dana Ballard is a published neuroscientist, marked "no relation". There are no addresses, and the contact email appears as an image. Faith references (CoTrinity, G_d) are hedged. Pass.

### Physics and forecasting spot checks
Bell/CHSH figures (Delft 2.42 ± 0.20, Tsirelson 2√2), PBR, Spekkens, Tegmark, DESI DR2 (2.8σ to 4.2σ; 3.1σ BAO+CMB) and the F10 threshold (ten times 170,000 u) are consistent across Chapters 6, 14 and 15, Chapter 21 and Appendix A.

### Build
`tools/build.py` and pandoc build cleanly to /tmp/cta_r2.epub. The TOC lists the Foreword, Chapters 1 to 24, the two interludes, "If this book moved you" and Appendices A to J.

**Verdict: SHIP.** The restructured BOOK.md had 0 critical and 0 major issues. The 14 minors are fixed in BOOK_R2.md.
