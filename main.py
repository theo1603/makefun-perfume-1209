"""
Candidates considered:

1. "Blend citrus, rose and jasmine oils with patchouli and vanilla
   in alcohol, let it sit for a few weeks, then filter and bottle
   it." (129 chars) This was V1. It is an evocative process sketch,
   but as a recipe it fails: no proportions, most of the public
   notes missing, no maceration discipline, no safety note. Nobody
   could follow it and land near the scent.

2. A note-by-note account naming every top, heart and base note
   with drops per note. Faithful, but fourteen notes at drop
   precision blows the 280-character gate before alcohol,
   maceration or safety get a word in. Grouping by layer is the
   only way fidelity and followability coexist at this length.

3. "Dissolve floral and citrus essences in alcohol, age until the
   sharp edges marry, then filter into a clean bottle." Pretty,
   and pure mood: no notes, no amounts, no timing, no warning.
   Vividness without a recipe loses to any followable entry.

Why V1 was revised: the brief asks for an original inspired-by
recreation from the public notes — ingredients, proportions,
maceration steps and safety — not the proprietary formula, which
this entry does not claim to reproduce. V1 gestured at the process
but gave a maker nothing to measure.

Final line (275 characters, gate max 280): a complete 30ml make in
one breath. Six millilitres of oils split evenly across the three
public layers — orange, mandarin, bergamot and orange blossom on
top; Turkish rose, jasmine, ylang-ylang and mimosa in the heart;
patchouli, white musk, vanilla, vetiver, tonka and opoponax in the
base — in 24ml perfumer's alcohol, a standard roughly 20 percent
parfum strength. Four weeks of dark maceration with a weekly shake
lets the sharp alcohol edge soften and the layers marry; filtering
before bottling removes sediment. It closes with the two safety
facts a home maker needs first: the blend is flammable, and it
should be patch-tested before wear. Every public note is named,
every step is measurable, and nothing pretends to be the original
house formula.

Revision critique (this pass): the equal 2/2/2 split is the weak
point. It is tidy, but perfumery is not: patchouli, vetiver and
opoponax are heavy, long-lived base materials, so a full third of
the oil load in the base would bury the bright citrus opening that
defines this scent family, while the volatile top notes need the
extra share precisely because they evaporate first. The numbers
are also ambiguous as written — "2 orange/mandarin/..." can be
misread as 2ml of each note, quadrupling the top. Draft V2 weights
the layers 2.5 / 2 / 1.5 (still 6ml oils in 24ml alcohol, still
roughly 20 percent) and says "total" once, up front, so every
figure after it reads as a layer total to be shared among its
notes. Checking the character cost.

V2 measured 281 characters — one over the 280 gate. The fix is
not to shave a note: "total" can go, because 2.5 + 2 + 1.5 = 6
already proves each figure is a layer total, and "macerate"
becomes "age" without losing the instruction. That frees room for
the other reproducibility gap in V1/V2: "perfumer's alcohol" alone
does not say how strong it is, and a maker using 70 percent
rubbing alcohol would get a cloudy, weak blend. V3 specifies
95 percent. Within-layer shares stay equal by necessity — at 280
characters, per-note weighting for fourteen notes is impossible,
and equal shares within a layer is the honest, followable default
a maker can then adjust by nose. V3 measured 274 characters,
inside the 280 gate — final, still an inspired-by recreation from
public notes, not the house formula.
"""

import os

LINE = "30ml inspired-by: 6ml oils (2.5 orange/mandarin/bergamot/orange blossom; 2 Turkish rose/jasmine/ylang-ylang/mimosa; 1.5 patchouli/white musk/vanilla/vetiver/tonka/opoponax) in 24ml 95% perfumer's alcohol; age dark 4 weeks, shake weekly, filter, bottle. Flammable—patch-test."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
