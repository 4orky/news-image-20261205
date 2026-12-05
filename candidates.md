# news-image-20261205 — design candidates

## Verified news of Saturday 5 December 2026 (searched 2026-12-05 08:50 CST)

Cross-checked across AP / Manila Times, AFP, Al Jazeera, Reuters,
Jagran Josh, Studmentor, The Hindu, Newsmriti. Items dated 5 Dec only.

1. **Sarov nuclear centre blast** — munitions blast at Russia's
   top nuclear research centre in Sarov kills 5; officials say no
   radiation risk (AP, AFP).
2. **Russian strikes on Ukraine kill 25** — strikes hit Kyiv,
   damage the German embassy; Germany summons Russia's ambassador
   (Jagran Josh, Studmentor).
3. **Papua riots kill 62** — unrest over self-rule in Papua,
   Indonesia leaves at least 62 dead, police say (AFP, Al Jazeera).
4. **Kim ends China state visit** — Kim Jong Un returns to North
   Korea after his first state visit to China, talks with Xi
   Jinping, ties to tighten (AFP, Reuters).
5. **Record El Nino** — WMO: the strongest El Nino ever recorded
   will persist into 2027, prolonging extreme weather risk
   (The Hindu).
6. **Gaza floods** — winter rains flood displacement camps in Gaza;
   a child killed (multiple).
7. **RBI hikes repo rate to 6%** — India's central bank raises its
   policy rate 50bp to tame inflation (Jagran Josh).
8. **Joshua Wong appeals** — Hong Kong activist appeals his
   10-year prison sentence (AFP).
9. **Kennedy Center ruling** — US judge lets Trump close, but not
   immediately demolish, the Kennedy Center (AP).
10. **Epstein files bill** — US Senate passes bill letting states
    and victims sue for the Epstein files (AP).
11. **Cuba airspace violation** — Cuba condemns a military jet
    flying over Havana (Times of India).
12. **Bitcoin tumbles ~14%** — encryption alert dents sentiment
    (Manila Times).

Judge weights (RULES.txt): 1) names the day + specific events of
that day; 2) selection & breadth across regions/fields; 3) reads
clearly from the image alone; 4) faithful, no hype/speculation as
fact; 5) craft, legible at ~300px, no garbled text. Detail for its
own sake does not count.

## Candidates (scored /10: date 2 + breadth 2 + readability 2 + faith 2 + craft 2)

### 1. Full-width lead + four vertical story cards + ticker
Masthead with the day in full; one wide lead panel across the top
(Sarov blast over the facility at night, headline + deck below the
art); a row of four tall story cards underneath (Ukraine, Papua,
Kim/China, El Nino), each with a small drawn scene on top and a
headline + deck below; a dark ticker strip at the foot (Gaza floods,
RBI 6%, Wong appeal).
Date 2, breadth 2, readability 2, faith 2, craft 2. **Total 10.**
The lead gets the full width so its headline stays big; four equal
cards give breadth without a hierarchy fight; every story is named
in plain type the judge can read at 300px.

### 2. Classic broadsheet: lead left, two stacked stories right
Masthead, big lead panel on the left half, two stacked secondaries
on the right, two more boxes in a middle row, ticker at the foot.
Date 2, breadth 2, readability 2, faith 2, craft 1 (yesterday's
winning shape for the same daily contest; reusing the exact
composition a second day reads as a template, not a fresh picture
of this day). **Total 9.** Rejected on craft/originality.

### 3. World map with pinned story scenes
Stylised continents, a small drawn scene at each pin, short labels.
Date 2, breadth 2, readability 1, faith 1, craft 1 (hand-drawn map
distorts geography; a wrong coastline reads as implausible; pins
crowd at 300px). **Total 7.**

### 4. Single dramatic lead: Sarov blast fills the page
One huge night scene, other stories as a small list under it.
Date 2, breadth 1, readability 1, faith 2, craft 2. **Total 8** —
one explosion swallows a world-news day.

### 5. Six equal tiles, no lead
Grid of six equal story tiles with icons and captions.
Date 1 (date gets no prominence), breadth 2, readability 2,
faith 2, craft 1 (flat, no hierarchy, reads like a dashboard).
**Total 8.**

### 6. Timeline strip: the day hour by hour left to right
Stories placed along a 00:00–24:00 line.
Date 2, breadth 1, readability 1 (exact times are unverified for
most stories — would force invented times), faith 0, craft 1.
**Total 5.** Rejected: invented times break criterion 4.

### 7. Magazine cover: one hero image + three cover lines
Glossy cover treatment, giant lead image, three teaser lines.
Date 1 (date small on a cover), breadth 1, readability 2, faith 2,
craft 2. **Total 8** — too little news for a news day.

### 8. Data poster: big numbers (5 dead, 25 killed, 62 dead, 6%)
Giant numerals as the visual, small captions underneath.
Date 1, breadth 2, readability 1 (numbers without context
confuse; three death tolls in a row read as one story),
faith 2, craft 1. **Total 7.**

### 9. Comic-strip panels: five drawn scenes in a row
Five illustrated panels, caption under each.
Date 1, breadth 1, readability 1, faith 1 (drawn scenes invite
invented detail), craft 2. **Total 6.**

### 10. Globe centrepiece with orbiting story cards
Big globe in the middle, story cards orbiting it.
Date 1, breadth 2, readability 1 (orbiting cards crowd and
shrink), faith 2, craft 1. **Total 7.**

### 11. Tabloid splash: one giant headline, red ink
"SAROV BLAST — 5 DEAD" across the whole width.
Date 1, breadth 1, readability 2, faith 1 (tabloid tone reads as
hype; the death toll as a splash cheapens the other stories),
craft 1. **Total 6.**

### 12. Split screen: lead image left, stacked stories right
Left half one tall illustration, right half four stacked text
stories with small icons.
Date 2, breadth 2, readability 1 (right column narrows to ~380px;
headlines wrap to three lines and shrink), faith 2, craft 1.
**Total 8** — the stack squeezes the four secondaries.

## Winner: candidate 1

Full-width lead + four vertical cards + ticker. Lead: Sarov blast
with a drawn night facility scene. Cards: Ukraine strikes (25
killed, German embassy hit), Papua riots (62 killed), Kim's China
visit ends, record El Nino persists into 2027. Ticker: Gaza floods,
RBI repo rate to 6%, Joshua Wong's appeal. Masthead names the day
in full: SATURDAY 5 DECEMBER 2026. Every fact is one of the twelve
verified items above; no invented times, numbers or quotes.

## Second-pass revision (render.py v1 -> v2, 2026-12-05 09:0x CST)

V1 defects found by reading the rendered PNG at 1024px and 300px:
1. The lead facility was a flat dark band; its lit windows floated
   above the blocks' roofs and the dome was hidden inside a block.
2. The Ukraine card deck ran to 4 lines and its last line was cut.
3. The Kim card headline wrapped to 3 lines and crowded its deck.
4. The El Nino card deck ran to 4 lines; "extremes." was cut.
5. The ticker wrapped to 2 lines and the second line was clipped
   by the strip's bottom edge.

Fixes applied (all in render.py, each a real edit, re-rendered and
re-read):
1. Blocks raised and lightened; windows now drawn per block, two
   rows just under each roof; chimney raised, dome lifted above
   its block's roof so both read.
2. Ukraine deck shortened to "Russian strikes hit Kyiv; the German
   embassy is damaged." (3 lines, fits).
3. Kim headline shortened to "Kim ends China state visit"
   (2 lines).
4. El Nino deck shortened to "UN: the record El Nino persists into
   2027, prolonging extremes." (3 lines, fits).
5. Ticker shortened to one line ("Gaza floods swamp camps · RBI
   lifts repo rate to 6% · Wong appeals 10-year sentence").
6. Globe heat wisps widened and thickened so they read as rising
   heat, not stray marks.

V2 re-read at 1024px and at 300px: every line sits inside its box,
nothing overlaps or is clipped, masthead/date/lead headline stay
legible at 300px. No further revision needed.
