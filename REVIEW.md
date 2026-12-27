Majors: 4. Minors: 6.

# REVIEW: CoTheoryAll, living edition 6 (W38, 26 December 2026)

A cold review by a separate Claude session that did not draft this edition. It read the Reading paths, Foreword, Prologue, Chapters 1 to 4, 15 (with 15.4 to 15.7), the new chapter passages (the white-paper retellings, the Chapter 19 waiting room, the Chapter 20 additions, the riddle answers), Appendices I, L, M, N, O and P, Appendix W0, and white papers W5, W7 and W8 in full. It searched the rest. It was written before reading any other review of this wave. It is not independent of the drafting system's maker (Chapter 8).

## Majors (fixed)

1. **A review record that did not exist.** Appendix I listed "Round W38 ... `REVIEW.md` at the root of the repository", but the edition had no REVIEW.md. This file is that record now, and the Appendix I line says what it is: a cold review by a separate Claude session.
2. **Reading claimed for this edition.** Appendix I's "Read by" line said the steward "has read every edition", and companion/book.json said the same. Without "so far", that claims edition 6. Both now say "every edition so far".
3. **Broken source entries in Appendix P.** About twenty entries had been cut mechanically from Appendix J and began or ended mid-sentence ("- and.", "…85, 166 (1952).", "list at.", "Text at.", "via.", "(."). One entry attached the 2026 *Nature* DOI for the Vienna sodium-cluster paper to the 2023 Bild cat-state paper. Each entry now reads as a whole source, and the DOI is no longer mis-attached. Where the use was traceable, "Used in" now names the chapter or appendix.
4. **An overgeneralisation about faiths (section 15.7).** "Most traditions would call that Observer G_d" is not true across traditions. It now reads "Many theistic traditions would call such an Observer G_d, each in its own words", and it names non-creator traditions as a different framing.

## Minors

1. Fixed: CP-04 called its paradox "veridical" on the strength of a prediction that has not been tested. It now says veridical *if* the predicted drift appears.
2. Fixed: Appendix M said the first three Drake factors are "reasonably measured". *n*~e~ is constrained only roughly, so it now says the first two are well measured and the third only roughly.
3. Fixed: companion/llms.txt sent readers to Appendix K for plain twins. The Glossary is Appendix G.
4. Open: most "other sources" in Appendix P are citations, not the 2–3 plain lines that design rule 23 asks for, and many still say only "Used in: Appendix J".
5. Open: Appendix M dates the CoDrake+ graphic "25 April 2026", while W5 and *The Aliens Awake* say "April 2026". The day is not checkable from the public record.
6. Open: Aliens Awake (edition 5) points to this book's Appendix M. The pointer is correct for edition 6, so the two must be released together.

## Checks

- Fact checks by web search, 26 December 2026. *Gödel, Escher, Bach: an Eternal Golden Braid*: Basic Books, 1979; Pulitzer Prize for General Nonfiction, 1980. The Thomas theorem: *The Child in America* (1928), W. I. and D. S. Thomas, wording as quoted; Merton, *Antioch Review* 1948. Sandberg, Drexler and Ord (2018): 53%–99.6% (galaxy) and 39%–85% (observable universe), after the update on the Fermi observation. Hanson et al. (2021): loud civilisations control 40–50% of the universe's volume, and we could meet them in about 200 Myr to 2 Gyr. All match the book.
- Cross-references checked: the Prologue's four corrections (Chapters 4 and 15, section 22.3, end of Chapter 24); every white paper's "plain retelling" chapter; Appendices M to P and W0 to W10; Appendix O's "word for word" (only the lead-in sentences are new, checked by script against base).
- Steward's essays: all ten cited are CITE or CITE-WITH-UPDATE in the living-sources list. None is DO-NOT-CITE.
- Privacy: no private names, family, contacts or local paths. no pen-name author is named, and card CS-27's home is given as "another CoCivium book".
- Faith: W7 and sections 15.4 to 15.7 rank no faith and reach no verdict on truth. Exclusivist positions are treated as reasoned. W7's scripture references check out.
- Readability, main chapters (Prologue to Chapter 24 and the Mythic coda; a sentence splitter that skips code, tables and verse): before (edition 5), average 16.1 words with 3.8% over 35 (77 of 2040). After, average 15.7 with 3.4% over 35 (81 of 2415). Both targets met.
- Build: tools/build.py, then pandoc with the workflow flags (--toc --toc-depth=1 --split-level=1) plus tools/cobook.css and tools/cobook.lua. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings, 0 infos.
