Majors: 0. Minors: 10.

# REVIEW_S7: cold editorial review of BOOK_R5.md ("CoTheoryAll", living edition 4) against BOOK_R4.md

Reviewer stance: independent senior editor (logic, physics, biology, forecasting, readability). I did not read REVIEW_S5, REVIEW_S6 or cta_r5work before writing these findings.

Method: I ran `diff BOOK_R4.md BOOK_R5.md` (405 lines) and read every changed or added passage in full. I also spot-checked Chapters 1, 2, 4 to 8, 10, 11, 13, 15, 17 to 21, 23 and 24, and Appendices A, B, C, E, F, G, I, J and K. Scripts used are in /home/claude/s7/ (labels.py, integ.py). The pre-fix copy is /home/claude/s7/BOOK_R5.pre_s7.md.

## 1. Label audit (by script, then by hand)

Label counts, R4 to R5: EST 84 to 97, HYP 53 to 59, SPEC 48 to 68, INT 34 to 49, PRED 46 to 47. No existing label was removed or changed; every change is an addition. This matches Appendix I's statement that no label was changed.

Every new label was judged by hand:

- **[HYP], new (Ch. 19 and its notation and turtles):** "a coupling which has come to sustain itself stays that way." It names a test (T19), a falsifier (published 2029-or-later Niterói surveillance below 80%), a date (end-2031) and the lapse rule, and it can fail. **Pass.** One minor issue (m4 below): in the prose, the claim had no timescale and no definition of "self-sustaining". Both are now added.
- **T19 must not predict anything that has already happened.** It requires mosquitoes collected in 2029 or later, so it cannot have happened yet. I checked the release dates against Anders et al. (2025): zones 1–2 ended May 2019, zone 3 July 2019, zone 4 December 2019, with no re-releases in zones 1–4. The 2023 figures (97–100% prevalence; dengue incidence 88.8% below the 2007–2016 baseline) are correct. The Cairns figure (above 0.93 in release suburbs in 2018) matches Ross et al. (2022). **Pass.**
- **New [EST] labels:** Martineau, Poincaré, Uexküll, endosymbiosis, Buchnera, *Wolbachia*. None of them is also called untested. The facts were checked, including the claim that the Sagan (Margulis) paper was submitted to at least fifteen journals (ASU Embryo Project). **Pass.**
- **New [SPEC] labels:** CoWatchers, futurecestors, observer-capability-first, "model quantum without being of it", and the strong form "all things co-evolve". Each is explicitly called un-failable, and none is called testable. Ch. 15 says what would *make* one a [HYP]; that is correct usage. **Pass.**
- **New [INT] labels:** naming, CoPentaty, CoWitnessed+, CoOmniVersa, and "the CoLaws turn on themselves". All are readings or positions, not tested claims. **Pass.** CoWitnessed+ edges towards a testable practice, but the text says plainly that it has no test.
- **PRED and ID inventory:** F1–F15, T1–T19, S1–S8 and PRED 1–5 are all present. The T19 row, the T19 detail and the "T9–T19" summary agree with Ch. 19.
- **The five CoLaws:** Somerville, Martineau, Poincaré, Uexküll and Margulis (candidate) each have a box, a short form, a notation block and turtles. Their short forms are the strong forms (two of which are [SPEC]). The book flags this in "every one of those five lines drops what its chapter keeps", which I judge adequate.

## 2. Facts in new material (web-checked)

- Inattentional blindness: about half of viewers miss the gorilla (Simons & Chabris 1999). OK.
- Martineau (1830s US travels; *How to Observe Morals and Manners*, 1838, which predates English use of "sociology"). OK.
- Poincaré (1902) is about 87 years before Worrall (1989), so "nearly a century" holds. OK.
- Uexküll's tick (butyric acid, warmth). OK.
- Margulis 1967, rejections, and later molecular confirmation. OK.
- Buchnera has never been cultured outside its host, and aposymbiotic aphids are stunted and largely sterile. OK.
- *Wolbachia* in Cairns and Niterói, and cytoplasmic incompatibility. OK.
- Laser speckle: the grain size of subjective speckle is set by the viewing aperture. OK.
- Ch. 21 solar: IRENA reported about 0.044 (2023), 0.043 (2024) and 0.044 (2025), so "flat since 2023" and "a fall of about a fifth" to reach 0.035 both hold. OK.
- F13 spot-check: the Forecasting Research Institute's July 2026 post says "likely parity", not outperformance, so F13 has not yet come true. OK.

## 3. Bridges between sections

These cross-references resolve and are accurate:

- Ch. 21 to Ch. 13 (the bakery and "yesterday's storm"), to Ch. 23 item 7, to Ch. 16 (a mind that resets), to Ch. 22 ("anchoring the future"), to Appendix A S2 (sandbox risk), and to Ch. 20 (the children's guard rail).
- Ch. 4's worked example to Ch. 7 P2.
- Ch. 19 to section 22.4 (simplex geometry; five vertices fix a 4D frame).
- Appendix B to Ch. 8's `supports(Li,Lj)` and to Ch. 17's [SPEC] strong form.

Ch. 15's list of what follows had not mentioned the fifth candidate (m3, fixed).

## 4. CoRelagram / CoPriMath pairs (Appendix B)

- **Confluence.** The nodes and relations match. The diagram, however, did not show "confluence ⊭ proof" (m7, fixed).
- **Martineau.** The diagram drew a `serves` relation and a `[need] → [new norm]` arrow that had no counterpart in the paired notation. Ch. 17's own notation block does carry it, so this was an omission, not an error (m8, fixed).

## 5. Integrity (by script)

- Every chapter and appendix reference resolves (Chapters 1–24, Appendices A–K), and every "section N.N" reference resolves.
- Every CoTerm used in the body is in the Glossary. The only unmatched forms the script found are inflections of glossed terms: CoRelagrams, CoStewards, CoScending, CoSaneGap (glossed as "CoSane Gap") and CoTrinity_1.
- The six new terms appear in Appendix G, Appendix H and Appendix K's "New in edition 4" list.

## 6. Meta AI credit

Meta AI is credited in the Foreword byline, in each passage it contributed to (Ch. 6, 7, 10 and 15, and the verse note), in Appendix I and in the Appendix J notes for Ch. 6, 7 and 15. CoWitnessed+ (Ch. 10) had no Appendix J note, although Appendix K says its credit is in Appendix J (m9, fixed).

## 7. Privacy and neutrality

- No private details: no addresses, family names, emails in text (the contact address is an image), or personal contacts.
- New religious references (G_d among the [SPEC] watchers) are held under P2 and labelled.
- No partisan content was added. The household advice is hedged ("not advice").

## Findings

No MAJOR issues: nothing in the new material would mislead a careful reader about a fact, a definition or falsifiability, and there is no privacy or neutrality breach.

Minors, all fixed in BOOK_R5.md unless noted:

- **m1 (Foreword).** "The CoLaws in five lines" listed the Margulis candidate without flagging it, while Ch. 19 insists it is "a candidate and not a CoLaw". Added "(a candidate)".
- **m2 (CoVerse).** "Hold a lamp against a wall": an ordinary lamp produces no speckle, and the plain twin ties the stanza to Ch. 6's laser image and to aperture. Changed to "Hold a laser to a wall".
- **m3 (Ch. 15 bridge list).** It said that three CoLaw candidates follow, with no mention of the fifth. Added a sentence.
- **m4 (Ch. 19 [HYP]).** In the prose, the hypothesis had no timescale (the notation has τ = 10y) and no operational meaning for "has come to sustain itself", which invited a "never really self-sustaining" escape when a case fails. Added "for at least a decade" and a one-line definition (the partner persists at high frequency after all human releases have stopped).
- **m5 (Ch. 7).** CoWatchers listed "the CoMetaAttractor" as a possible watcher, while Ch. 12 defines the CMA strictly as a revisable portfolio of futures, "not a detected force". Added "(in the mythic sense, not Chapter 12's working portfolio of futures)".
- **m6 (Ch. 21).** F9 (no spontaneous collapse) was called a bet against "the book's own most attractive speculation", but collapse models are rival programmes the book airs (Ch. 15), not its own idea. Reworded to name Ch. 6's resolution floor and Ch. 15's "quantum theory with an edge".
- **m7 (Appendix B, Confluence relagram).** Added "(a signal, not proof)" so the diagram carries the "⊭ proof" line.
- **m8 (Appendix B, Martineau pair).** Added `serves(n, need(n))` and the new-norm relation to the notation, so both surfaces carry the same nodes. It is marked as the chapter's nuance, checked by Ch. 17's need test.
- **m9 (Appendix J).** Added a Ch. 10 note crediting Meta AI for CoWitnessed+.
- **m10 (Appendix C, Margulis turtles).** T5 was listed before T4. Renumbered in order.

Not changed:

- **Ch. 21's science-bets paragraph** still opens "Several bet *against* the book's own ideas" and then calls F11 a bet on pace. This is a slight tension, but it is explained in the next sentences. It could be tidied in edition 5.
- **The Margulis turtle T0** begins with the near-universal clause "things that persist together change each other", which is close to the [SPEC] strong form. Suggestion for edition 5: make T0 "some loops close; self-sustaining couplings stay put".
- **"*Aedes aegypti* … is naturally free of it":** this is the consensus, but a few contested field reports exist. "Generally" would be safer.

## Build

`cp BOOK_R5.md manuscript/BOOK.md && python3 tools/build.py && pandoc ... -o /tmp/cta_r5d.epub` exit 0; build.py printed "ok"; /tmp/cta_r5d.epub written (429,143 bytes).
