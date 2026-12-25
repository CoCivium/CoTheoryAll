Majors: 1. Minors: 17.

# Review S6: CoTheoryAll, living edition 4 (BOOK_R5.md vs BOOK_R4.md)

I reviewed this as a cold, independent editor and wrote it before reading REVIEW_S5.md or cta_r5work/. Method: I read every changed or added passage in `diff BOOK_R4.md BOOK_R5.md` in full (about 318 changed lines), read Chapters 4, 6 to 8, 10, 15 to 19 and 21 and Appendices A, B (new section) and E in full, and spot-checked the rest. Integrity was checked by script.

## Fixed in BOOK_R5.md

### MAJOR

**M1. The candidate fifth CoLaw's weak form is labelled [HYP] with test T19, but the text calls it established, and T19 does not test it.**
Chapter 19 says "Biology has clear closures… That closure happens is therefore already established", and the notation agrees (`weak form: ∃ loops L : closed(L) … [EST: Buchnera]`). Yet the prose said "The weak form is a hypothesis [HYP]…". The Glossary, Appendix K and the edition note all said "weak form [HYP] with test T19".
T19 tests a different and narrower claim: that a self-sustaining coupling stays put. The chapter itself says the wMel case is not closure. A failed T19 could not touch "some loops close".
A reader of the Glossary would therefore be misled about what is falsifiable.
Fix: the weak form is now [EST] everywhere. The narrower hypothesis, that a self-sustaining coupling stays put, carries [HYP] and T19. This was changed in Chapter 19, the Glossary, Appendix K and the edition note. The notation and the turtles box were already right.

### Minor

1. The edition note said Chapter 21 was rewritten "at about three times the length". By word count it went from 570 to 1,172 words, so it now says "about twice".
2. T19 said collections in 2029 or later were "ten years after the last releases". In fact Zone 4's releases ended in December 2019 (Anders et al. 2025), so the text now says "about ten years", gives the May to December 2019 dates, and the Appendix A details match. The window is unchanged.
3. The Notes put Niterói wMel at 97–100% "in monitoring from 2021 to 2023". The source gives July to October 2023 for each zone, which is what the chapter says, so the Notes now match.
4. Margulis was presented as if she originated endosymbiosis. The text now says she was reviving older, neglected proposals (Altmann, Kozo-Polyansky and Wallin are named by the ASU Embryo Project).
5. Simons and Chabris used a video of people passing basketballs, not "a basketball game". Corrected.
6. Chapter 16 opened with the new bridge and then repeated "Chapter 15 asked what the world is made of…". The repeat was cut.
7. "The old courtroom version", introducing *three witnesses who read the same newspaper*, had no attestation. It now reads "A courtroom version".
8. Poincaré: the text said "a century before" Worrall, but the gap is 87 years, so it now says "nearly a century". It also called his objects "furniture", which collided with the book's new meaning of *furniture* (a claim with no way to fail); that is now "cast of objects".
9. Chapter 21 said "Appendix A says why" there is no testable form for the sandbox worry, but Appendix A gives no reason. Reworded.
10. The Appendix E opener said "four tests, one of them dated". Three carry dates (2031, 2031 and 2033), so it now says that, and "a precedent for every one" was softened.
11. In the Appendix B Martineau relagram, the "corollary" (`death(n) ⊭ death(need(n))`) does not follow from `lifetime < ∞`. It is now called the chapter's nuance. The strong-form line is tagged [SPEC], as Chapter 17 requires.
12. The confluence relagram showed `fits` only for L1–L2 and L2–L3, while the notation says ∀i≠j. The L3~L1 edge was added.
13. "Every CoPriMath statement can be drawn as a CoRelagram, and every CoRelagram read back" was an unlabelled universal claim, and it contradicted the Notes ("no canonical graphical calculus … is claimed"). It is now stated as a design aim, not a shown result.
14. CoOmni+ was used in the Glossary without a gloss. Its plain twin is now given inline, pointing to Appendix K.
15. Chapter 23 item 9 still said "the three CoLaw candidates" although there are now four, plus Margulis. It now says "the CoLaw candidates".
16. In Chapter 15, the [SPEC] justification ("'need it to' has no measure") covered only the first of the two Meta AI seeds. A clause was added for the "model without being of it" seed.
17. Martineau "noted them down as things with dates" was an embellishment no source supports. It now says she treated norms as "things with histories".

## Checked and found sound

- **Margulis:** *J. Theor. Biol.* 14, 225–274 (1967), published as Lynn Sagan. "At least fifteen journals" is confirmed by the ASU Embryo Project. Molecular confirmation came in the late 1970s. *Buchnera* is unculturable, and aposymbiotic aphids grow and reproduce poorly; Shigenobu et al. 2000 (*Nature* 407, 81) is correct.
- **Wolbachia/wMel:** Anders et al., *Trop. Med. Infect. Dis.* 10(9):237 (2025) is confirmed. Zones 1 to 4 were completed in 2019. wMel was 97–100% in July to October 2023, about four years post-release. Dengue incidence was 88.8% lower (95% CI 77.9–94.4) against a 2007–2016 baseline. For Cairns, Ross et al. 2022 (PLoS Pathog., doi 10.1371/journal.ppat.1010256) gives frequencies above 0.93 in all release suburbs in 2018, from first releases in 2011. The book correctly treats *Ae. aegypti* as naturally uninfected and wMel as self-sustaining but not closed. Hoffmann 2011 and Utarini 2021 are correct.
- **T19:** it has a date (end-2031), a falsifier (below 80% pooled) and a lapse rule (none published by end-2031). The site choice avoids an already-settled forecast. It appears in the Appendix A table, the T9–T19 summary and the details.
- **Asimov, Dilov and Kesarovski:** this passage is unchanged from R4 and matches the sources. "Runaround" is 1942. Dilov's fourth law ("establish its identity as a robot") is 1974. Kesarovski's fifth ("must know it is a robot") is 1983.
- **Martineau:** US travels 1834–36, *Society in America* 1837, *How to Observe Morals and Manners* 1838, and the Comte translation 1853. All correct.
- **Uexküll:** 1909 and 1934 are correct; the 1934 title is the English rendering of *Streifzüge*.
- **Simons and Chabris:** *Perception* 28, 1059 (1999); "about half" is correct.
- **Laser speckle:** subjective speckle grain is set by the eye's aperture, so the physics is correct. It is properly called a picture, not an argument, and carries a safety note.
- **Labels:** no [SPEC] is called testable. This covers CoWatchers, futurecestors, the observer-capability reading, the strong co-evolution form and the "Maybe we are" provocation. [INT] is used for readings and names (namesake choice, CoWitnessed+, CoPentaty, CoOmniVersa, self-application). The Meta AI seeds are labelled and credited in the text, Appendix J and Appendix K. They are dated 25 December 2026 in the Notes and called "December 2026 sessions" in the text, which is consistent.
- **Bridges:** cross-chapter claims were checked against their targets: Ch 13 bakery and storm, Ch 16 becomes versus evaporates, Ch 22 "anchoring the future", Ch 23 item 7, the Ch 20 guard rail, Ch 7 P2 and P4, the Ch 3 loss ledger and round-trip test, and Ch 4 leg-smuggling. No misstatements beyond item 9.
- **Padding:** the fireside additions are short and each lands a point. Chapter 21's expansion adds substance (why each hope is low-confidence, the F8, F9 and F11 self-bets, practical actions). Nothing needed cutting except the Chapter 16 duplicate.
- **Integrity (script):** all 41 R4 IDs are present, and T19 is the only new one. All Chapter, Ch., Appendix and section cross-references resolve. Every CoTerm in the body is in the Glossary, apart from inflections (CoScend, CoRelagrams), parts of names (CoEvolution) and items carried over from R4. CoEcho+ is explicitly disclaimed.
- **Privacy and neutrality:** no private persons appear, and the garden scene is anonymous and fictional. No partisan content was found.

## Not changed (noted)

- Chapter 4's worked example puts the "unseen beings" premise on leg ‹M›. That is defensible, but a reader might expect ‹N›/SYMBOLIC.
- "The five CoLaws in one line each": all five are candidates, and only Margulis is marked as one. This is acceptable because the chapters title the other four as candidates.

Build: test build run from cta_restructure after these fixes; build.py printed "ok", pandoc exited 0, /tmp/cta_r5c.epub written (428,893 bytes).
