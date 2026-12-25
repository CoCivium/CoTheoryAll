Majors: 0. Minors: 8.

# Review S4: BOOK_R4.md (CoTheoryAll, living edition 3)

Cold review. Scope: the R3 to R4 changes, Appendix G (Glossary) and the new Appendix K. All fixes were made in BOOK_R4.md, inside that scope.

## Checks run

1. **CoLaws vs laws.** I listed every remaining "law/laws/Law" outside "CoLaw" in the body by script. What is left is established science (the second law, the laws of thermodynamics, "a lead, not a law", "not a law of nature"), Asimov, Dilov and Kesarovski and their sources, essay titles (AI CoSanity Laws), and one open question (Ch. 9, "a law of open systems?"). That is consistent. All CoCivium candidates now say CoLaw. The synth-notation identifiers `LAW_1`, `LAW_NORM`, `LAW_THEORY` and `LAW_MIND` (App. B) are left as they are: they are code-like names, and renaming only the one on a changed line would make them inconsistent. The new passage is labelled [INT]. I checked the eponyms against the latest CoLaws seed (w36 output, 25 Dec 2026). It marks Martineau, Poincaré (replacing Fleck) and Uexküll as "name chosen by the steward", so "names chosen in CoCivium's CoLaws seed" is accurate.
2. **Glossary coverage.** A script collected every Co[A-Z] word, G_d word, Civ1/2 and Co-n-ads from the whole book except Appendices G and K, and every curated Atlas term name found in that text. All are covered by a Glossary row. The only words not matched literally are plurals, inflections or numbered instances already explained in a row (CoLaw, CoStewards, CoScending, CoSaneGap, CoTrinity1/2/_1, CoQuadraty1), or names the Glossary mentions as "not this" (CoEcho+, CoGoldenBraid+).
3. **Appendix K vs coterm_atlas_r0.json** (script):
   - Each of the 28 status/cluster groups has its heading count equal to its entry count and to the JSON.
   - All 444 terms are present and sorted alphabetically within each group, with none missing and none extra.
   - Plain twins and meanings match the JSON exactly. The one apparent difference is markdown escaping of "->", which renders correctly.
   - The totals are right: 113/183/148, and 13,110 long tail (311 candidate and 12,799 possible).
   - The long-tail cluster table matches the JSON cell by cell, and its row and column totals add up.
   - All 15 conflict notes match the JSON text. They are exactly the conflicts whose terms appear in the book.
   - IA is marked as settled.
   - The repo copy of the Atlas (cocivium docs/coterms) is byte-identical to the reference.
4. **Build.** I followed the given recipe. The build printed "ok", the EPUB was built, and pandoc gave no warnings. In the XHTML there are no stray `**`, backslash escapes or pipe-table remnants. The Glossary is one table with 83 rows plus the header, as in the source. Appendix K has 460 `<li>`: 444 terms, 15 conflicts and 1 unrelated. It also has 5 h2 and 28 h3. I rendered page 1 of the Glossary (ch035) and of Appendix K (ch039) and looked at them. Both are clean. On a phone-width page the Glossary table's right column runs to the edge. That is the existing table CSS, not this change, and it is noted only.
5. **Privacy.** There are no email addresses. The only personal name is rick Ballard, apart from published historical and scientific authors. "Meta AI" is a product name.

## Minors (all fixed)

1. **Ch. 19, "Why CoLaws, not laws".** The passage stated "No rail or guardrail holds everywhere, even in a closed system" as a flat fact about the world. [INT] marks a reading, and it does not exempt a world claim. It is now attributed as rick Ballard's reading [rB], with the added sentence "That is a choice of word, not a finding."
2. **Same passage.** It said a CoLaw expects "as Poincaré's CoLaw says, to leave its structure behind". But Poincaré's CoLaw says only *the best* theories leave their structure. Now: "if it is among the best, to leave its structure behind, as Poincaré's CoLaw says."
3. **Glossary, CoLaws row.** "Not 'laws': no rail holds everywhere" is now "on the steward's reading, no rail holds everywhere".
4. **Glossary, CoTermable.** It said "not yet in the CoTerm Atlas". In fact the Atlas has CoTermable as a curated *candidate* ("worth turning into a CoTerm"), and Appendix K lists it, so the two contradicted each other. The row now gives the Atlas twin and notes that the book uses the term more narrowly for the name-only long tail. Its status is now "Candidate (Atlas)".
5. **Glossary, CoTrinity.** It said "not yet in the CoTerm Atlas", but the Atlas long tail has CoTrinity as a name-only entry. It now says "in the CoTerm Atlas only as a name (a CoTermable), without a definition". CoQuadraty, Co-n-ads and CoTime0 are truly absent from the Atlas, so they are unchanged.
6. **Appendix K, long-tail location.** It gave the path as `docs/CoTerms/...`, but the files are at `docs/coterms/` in the CoCivium repo. GitHub paths are case-sensitive, so the old path would 404. Corrected.
7. **Appendix K, settled conflicts.** "The steward has settled two: IA ... and OE ..." implied that OE is one of the 15 listed Atlas conflicts, and it is not in the Atlas at all. The text now says the steward has settled one of them (IA), plus one abbreviation the Atlas does not flag (OE, used once in the Notes).
8. **Appendix K, Somerville entry.** The generated list prints the Atlas name "Somerville's Law of Confluence", which clashes with the book's CoLaws rule. The entry is kept verbatim, because K is a faithful register. The intro now says that names follow the Atlas, which predates the CoLaws wording. The Foreword line that said K "registers all of CoCivium's CoTerms" now says it lists all curated CoTerms and counts the rest.

## Not changed (noted)

- "Core Laws" in Appendix K is an Atlas term name, kept verbatim under the same intro note.
- The Atlas commit message in the repo says "37 conflicts", but the JSON has 30. The book follows the JSON, which is correct.
- manuscript/BOOK.md now holds the fixed R4, as a result of the test-build step.
