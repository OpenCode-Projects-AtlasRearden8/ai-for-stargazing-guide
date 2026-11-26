# Verifying Astronomy Claims Against Official Sources

This is the most important lesson in the manual. Not because AI is bad, but
because astronomy is full of numbers that sound authoritative and are easy to
get slightly wrong: a date, a magnitude, a distance, a coordinate, a shower
peak.

The habit you build here will serve you in every hobby and every job:

> **Separate the claim from the source, then go to the source.**

## The source ladder

Not all sources are equal. For beginner fact-checking, use this ladder from
most to least authoritative for the specific claim.

**1. Primary official sources**

- **NASA** — mission pages, science explainers, images, and data.
  <https://science.nasa.gov/>
- **JPL Solar System Dynamics** — planet positions, orbits, and ephemerides.
  <https://ssd.jpl.nasa.gov/>
- **JPL Horizons** — precise positions for a specific time and place.
  <https://ssd.jpl.nasa.gov/horizons/>
- **IAU** — official names and naming conventions for astronomical objects.
  <https://www.iau.org/>
- **Minor Planet Center** — asteroids, comets, and small-body designations.
  <https://minorplanetcenter.net/>
- **SIMBAD** — curated astronomical object data and bibliography.
  <https://simbad.cds.unistra.fr/>
- **NED** — NASA/IPAC Extragalactic Database for galaxies.
  <https://ned.ipac.caltech.edu/>
- **AAVSO** — variable star observations and light curves.
  <https://www.aavso.org/>
- **International Meteor Organization** — meteor shower data and rates.
  <https://www.imo.net/>
- **ESA Gaia** — precise stellar distances and motions.
  <https://www.cosmos.esa.int/web/gaia>

**2. Reputable secondary sources**

- Major observatories, planetariums, and university astronomy departments.
- Established astronomy magazines and their fact-checked guides.
- Your local astronomy club, especially for local sky conditions and events.

**3. Useful but not final**

- Wikipedia and general reference sites. Great for orientation, not for the
  final number.
- Planetarium apps. Excellent for "what is up tonight," but check the clock,
  location, and catalog version.
- Weather and light-pollution sites. Useful, but they are forecasts and models.

**4. AI chat output**

A drafting partner. Treat every specific fact as unverified until you check it.

## A five-step verification routine

Use this for any claim that matters.

1. **Write the claim as a sentence.** "Jupiter is visible in the southeast at
   10 p.m. in mid-October 2026 from northern Indiana."
2. **Name the claim type.** Position, date, brightness, distance, name, or
   physical description.
3. **Go to the matching source.** Position → JPL or planetarium app. Name →
   IAU or SIMBAD. Distance → NASA, Gaia, or NED. Meteor shower → IMO.
4. **Check the details.** Date, time zone, location, epoch (J2000 or current),
   and units. A right answer with the wrong time zone is still wrong for you.
5. **Record what you found.** Add the source and the date you checked to your
   log or notes.

If two independent official sources disagree, note the disagreement instead of
forcing certainty. Astronomy has genuine uncertainty, especially for distances
and faint-object data.

## What "official" means in practice

There is no single website that owns every astronomy fact.

- The **IAU** is the official authority for naming objects and features.
- **JPL** is the standard for solar system ephemerides.
- **NASA** and **ESA** are authoritative for their missions and data.
- **SIMBAD** and **NED** are curated databases with links to the scientific
  literature.
- **AAVSO** is the hub for variable star observations, much of it from skilled
  amateurs.
- **IMO** coordinates meteor shower data.

For a beginner, "official enough" means: a source run by the relevant agency,
professional body, or curated database, with a date and a clear method.

## Common AI errors and how to catch them

| Claim | Typical AI mistake | Check with |
| --- | --- | --- |
| Moon phase | Right phase, wrong date or time zone | NASA Moon pages, timeanddate, app |
| Planet visibility | Uses last year's sky | JPL, planetarium app |
| Object name | Invents a catalog number | SIMBAD, IAU |
| Magnitude | Flips the scale or confuses apparent/absolute | SIMBAD, NASA |
| Distance | Uses an outdated value | NASA, Gaia, NED |
| Meteor shower peak | Gives a fixed date every year | IMO |
| Coordinates | Mixes J2000 and current epoch | SIMBAD, app |
| "Best time" | Ignores latitude, season, and twilight | Planetarium app |
| Image caption | Misidentifies a famous photo | NASA image gallery, ESA |

A useful tell: AI often gives a very precise number with no source. Precision
is not accuracy. "About 2.5 million light-years" is safer than "2,537,000
light-years" when the underlying measurement has uncertainty.

## Ask AI for a verification plan

You can use AI to organize the checking, as long as you do the checking.

```text
Here is a claim I want to verify: "[paste the claim]".

Task: Identify what type of claim this is, list the two best official sources
I should check, and give me the exact search terms or page to use. Tell me
what details (date, time zone, epoch, units) could make a technically correct
fact wrong for my situation.

Do not answer the claim yourself. Just give me the verification plan.
```

That last instruction is powerful. It keeps the assistant in the role of
librarian rather than oracle.

## Check the citation, not just the claim

AI can invent a plausible-looking citation. Before you trust it:

- Does the URL actually load?
- Does the page actually contain the claim?
- Is the page current, and does it show a date?
- Is it the primary source, or a summary of a summary?
- For a paper, is there a DOI or an ADS record?
  <https://ui.adsabs.harvard.edu/>

If a citation cannot be found, treat the claim as unsupported. That is not
rude. It is good practice.

For a pocket version of this routine, print the
[Field Quick Reference](../checklists/field-quick-reference.md).

## A fact-check worksheet

Copy this into your notes for any claim you care about.

```text
Claim:
Claim type (position / date / brightness / distance / name / other):
Where I heard it:
Official source 1 + date checked:
Official source 2 + date checked:
Details that affect me (time zone, latitude, epoch, units):
Verdict (confirmed / corrected / uncertain):
What I will write in my log:
```

## Worked example: "The Perseids peak on August 12"

This is a common claim. Here is how to check it without spoiling the fun.

1. **Claim type:** date and meteor shower behavior.
2. **Source:** International Meteor Organization shower calendar.
3. **Details:** peak dates shift slightly year to year; the radiant and Moon
   phase affect what you actually see; your latitude matters.
4. **Verdict:** "Around August 12" is a reasonable shorthand, but the exact
   peak and best viewing window should be checked for the current year.
5. **Log note:** "Perseids active mid-August; checked IMO for the 2026 peak and
   Moon conditions."

You still enjoy the shower. You just do not repeat a precise claim that might
be wrong.

## Worked example: "Jupiter is in Taurus tonight"

1. **Claim type:** position.
2. **Source:** JPL Horizons or a planetarium app set to your date, time, and
   location.
3. **Details:** Jupiter moves slowly, but "tonight" depends on the date. The
   constellation can change over months.
4. **Verdict:** confirm in the app. If the app shows Jupiter in Gemini, the
   claim is wrong for your date.
5. **Log note:** "Jupiter in [constellation], confirmed in Stellarium on
   [date]."

## When you cannot verify something

Sometimes the source is behind a paywall, the object is obscure, or the data is
genuinely uncertain. In that case:

- say "uncertain" in your log;
- note what you did check;
- ask a local club or an online astronomy community;
- avoid repeating the claim as fact.

Humility is part of good science, and it makes you a better observer.

## Exercise: fact-check three claims

Take three claims from an AI answer, a video, or a friend. For each:

1. Write the claim.
2. Classify it.
3. Check it against one official source.
4. Write a one-line verdict with the source and date.

Do this once a week for a month and it becomes automatic.

Next: [Prompt Library](07-prompt-library.md)
