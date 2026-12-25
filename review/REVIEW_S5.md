# REVIEW_S5: cold editorial review of BOOK_R5.md (living edition 4)

Majors: 4. Minors: 11.

Method: I read the diff from BOOK_R4.md to BOOK_R5.md (385 lines) in full and spot-checked the rest. I verified the new facts by web search and ran an integrity script over IDs, Glossary coverage and cross-references. I did not open cta_r5work/ before writing these findings. All 4 majors and 9 of the 11 minors are fixed in BOOK_R5.md. The test build succeeds (/tmp/cta_r5b.epub).

## Facts checked

- **Margulis.** Published as Sagan, L., *J. Theor. Biol.* 14, 225–274 (1967), after at least fifteen submissions (ASU Embryo Project). The book's claim covers mitochondria and plastids, which were later confirmed. It does not claim her flagella proposal, which was never confirmed. Correct.
- **Niterói** (Anders et al., *Trop. Med. Infect. Dis.* 10(9):237, 2025). The zone 1–4 releases ended in 2019. The 97–100% wMel figure is from July to October 2023, about 44–53 months after release. Dengue incidence fell by 88.8%. Correct, but see minor 7 on the dates.
- **Asimov, Dilov, Kesarovski.** "Runaround" (1942). The Zeroth Law is explicit in *Robots and Empire* (1985). Dilov's fourth law is from *Icarus's Way* (1974). Kesarovski's "The Fifth Law of Robotics" is from 1983, and its wording matches. Correct.
- **Other sources.** Simons & Chabris (1999) and the Martineau, Poincaré and Uexküll attributions are correct. The IRENA figures behind "about a fifth" in Chapter 21 agree with F14.

## MAJOR (all fixed)

1. **Wolbachia was called a "closed loop", against the book's own definition (Ch19, App B, App C).** The book defines closure as each partner being non-viable without the other. *Aedes aegypti* is naturally free of *Wolbachia* and thrives without it. wMel persists through maternal transmission and cytoplasmic incompatibility, not through mutual dependence. Fix: the case is now "a loop that holds itself, though it has not closed". Closure is shown as established by *Buchnera*. T19 and turtle T3 now test the dated part: that a coupling which sustains itself stays put. A rail SELF_SUSTAINING_NE_CLOSED was added.
2. **T19 may already have been settled, and its range rested on a false date.** The text said the earliest sites reach ten years in 2027–2029. In fact the Cairns releases were in 2011 and passed ten years in 2021. A 2022 paper is titled "A decade of stability for wMel..." (Ross et al., *PLoS Pathog.* 18:e1010256; above 0.93 in 2018). Because the test named no site, it risked repeating the very error that Appendix I says was fixed once already. Fix: T19 now names Niterói zones 1–4, mosquitoes collected in 2029 or later, pooled, at or above 80%, published by end-2031, with the lapse rule. It now gives the reason for naming the site. The Chapter 19 text, table row, Appendix A entry, notation, turtles, Appendix I and Notes are all updated, and the Ross 2022 citation is added.
3. **Chapter 4 presented an unrun code result as an event.** "Here is one it blocked ... The code refused" sat directly under "[INF; from our own drafts, untested]". It also claimed Chapter 7 "says so in those words", which it does not. Fix: the passage is now "would have blocked, worked by hand", says the sketch has not been run, and describes Chapter 7 accurately (P2 plus precaution).
4. **The CoRelagram/CoPriMath confluence pair did not translate (App B).** The notation (`supports(Li,Lj)`, mutual fit, no claim node) and the diagram (lines supporting [claim C], no mutual fit) gave two different definitions. Fix: the notation now carries C, `supports(Li,C)`, `fits(Li,Lj)` and `independent(Li,Lj)`, and the diagram has the matching nodes and edges. The text explains how this relates to Chapter 8's notation.

## MINOR

1. Chapter 21 said all three "bet against" forecasts bet against the book's speculation. F11 does not: per Chapter 15, it failing would be a point *for* quantum foundations. Fixed (F8 and F9 are bets against it; F11 is a bet on the pace of experiment).
2. The laser-splash image told readers to hold "an eye close to" a laser's light. This is now a low-power pointer, aimed away from anyone's eyes. Fixed.
3. The CoWatchers plain twin said "waiting kindly", which attributes benevolence to beings labelled [SPEC]. The chapter text does not say it. Fixed in G, H and K.
4. Appendix K credited Meta AI with the Margulis CoLaw and CoPentaty, which contradicts Appendix I and Appendix J (four Meta AI seeds only). Fixed to match.
5. The diagrams were 47–49 characters wide, which wraps on a phone at 0.8em with pre-wrap and breaks the drawing. Fixed: every line in the new pairs is now 40 characters or fewer.
6. The Martineau pair translated a corollary, not the CoLaw itself. Fixed: `lifetime(n) < ∞` added, and the corollary is labelled.
7. The Niterói figure was said to be from monitoring "in 2021 to 2023". The 97–100% figure is from July to October 2023. Fixed.
8. The T19 entry ran into the T9–T19 paragraph because there was no blank line. Fixed.
9. "*Buchnera*, which have not been cultured apart" was imprecise. Fixed (the bacterium is unculturable, and aposymbiotic aphids do poorly).
10. CoSaneGap (App B) has no Glossary row. This predates edition 4 and is not fixed. Other script hits are inflections of glossed terms (CoRelagrams, CoStewards, CoScending) and a `###`-level 16.2, which resolves.
11. Chapter 19's section heading still reads "The three CoLaws as a CoTrinity, and a CoQuadraty", although five now follow. The candidate also sits in a chapter titled for Uexküll's CoLaw. Editorial preference; not fixed.

## Passed

- **Labels.** No [SPEC] is called testable. The CoPlanck+ seed's reason is exact. CoWatchers and futurecestors are [SPEC] under P2. CoWitnessed+ is [INT], described as a practice, and points to the separation test. No seed is presented as established. The new [HYP] (the weak form) has T19.
- **Hooks and handoffs.** These checked out against the chapters: Chapter 13 bakery, Chapter 23 item 7, Chapter 22 anchoring, the Chapter 20 guard rail, the Chapter 15 conclusion and the Chapter 16 hook.
- **Deepened sections.** Chapter 21 and Appendix E, F and G are mostly substantive, not padding.
- **New CoVerse stanzas.** They are good and marked not locked.
- **IDs.** All R4 IDs are present; the only new ones are T19 and LAW_COEVO. Chapter, appendix and section references resolve.
- **Privacy and neutrality.** No private persons other than rick Ballard. No partisan content.
