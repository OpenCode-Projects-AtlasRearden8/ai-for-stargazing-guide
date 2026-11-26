# Prompt Library

Copy these, replace the bracketed parts, and edit until they sound like you.
Good prompts are a conversation, not a magic spell. The follow-up questions are
where the real help happens.

A reminder before you paste: remove names, exact addresses, and anything
private. A region and a month are enough for astronomy.

## Planning

### A realistic session plan

```text
You are a patient amateur astronomy mentor.

Context: I am a [beginner / returning / intermediate] observer in [region].
I have [eyes / binoculars / telescope / camera]. I can observe on [night] from
[time] to [time] local time. The sky is [dark / suburban / city], roughly
Bortle [number] if known.

Task: Draft a realistic session plan with three targets: one easy anchor, one
new object, and one backup. Include a simple timeline with setup, dark
adaptation, observing, and teardown.

Constraints: Plain English, under 400 words, and list the facts I should verify
in a planetarium app or official source.
```

### A target list for your gear

```text
Give me five objects that are well placed in [month] from [region] for
[binoculars / a small telescope / naked eye]. For each: name, type, approximate
brightness, how to find it, and what it looks like. Order them from easiest to
hardest. Mark any fact I should verify, and do not invent catalog numbers.
```

### A low-energy session

```text
I am tired and have about 20 minutes outside. I have [gear] and live in
[region]. Give me one very easy target and a two-sentence reason to look at it.
No long checklist. Just the one thing and how to find it.
```

### A cloudy-night backup

```text
It is cloudy tonight. Give me a 30-minute indoor astronomy activity for a
beginner that does not require buying anything: a planetarium app exercise, a
log review, or a short learning task. Keep it gentle and practical.
```

## Identifying objects

### "What did I see?"

```text
I am in [region], looking [direction] at about [time] local time on [date].
I see [describe brightness, color, twinkling, movement, nearby stars]. What are
the three most likely candidates, and how can I tell them apart? Mark what I
should verify in a planetarium app.
```

### "How do I find this object?"

```text
Explain how to star-hop to [object] from [anchor constellation or star] for a
beginner using [binoculars / finder scope]. Give me small steps, what I should
see at each step, and one common wrong turn. Tell me what to verify.
```

### Identify a photo, carefully

```text
I have a wide-field sky photo taken in [region] on [date] at about [time].
I removed the location metadata before uploading. The bright pattern looks like
[describe the shape]. Suggest the most likely constellation and two or three
objects that might be in frame. State your uncertainty, do not invent catalog
numbers, and tell me how to verify the field with Astrometry.net, a planetarium
app, and SIMBAD.
```

### "Is this a planet or a star?"

```text
I saw a bright point in the [direction] at [time] on [date] from [region]. It
was [steady / twinkling / moving]. Is it more likely a planet, a star, a
satellite, or an aircraft? Explain your reasoning and tell me how to confirm it.
```

## Astrophotography

### Starting settings

```text
You are a patient astrophotography mentor. I have [camera and lens] on a
[fixed tripod / tracking mount]. I want to photograph [target] from a Bortle
[number] site in [month]. I am a beginner.

Give me starting aperture, shutter speed, ISO, and focus method. Explain what
to change first if the image is too dark or the stars are trailed. Do not
recommend gear purchases.
```

### Diagnosing a bad photo

```text
Here is what went wrong with my astrophoto: [describe the problem: trailed
stars, noisy image, soft focus, gradients, purple corners]. My settings were
[aperture, shutter, ISO, focal length]. Give me the three most likely causes
and a simple test for each. Ask me a question if you need more information.
```

### A stacking workflow

```text
Walk me through a beginner stacking workflow for [target] using [free software].
Explain lights, darks, flats, and bias frames in plain English. Tell me how many
of each to start with and how to know whether the result is improving. Do not
assume I have a tracking mount.
```

## Observation log

### Turn notes into a clean entry

```text
Rewrite these observing notes as a clear log entry. Preserve every fact and
every uncertainty. Do not add details I did not observe. Keep it under 180
words.

Notes: [paste notes]
```

### Monthly review

```text
Here are my observing notes for [month]. Summarize what I saw, which targets I
revisited, and what conditions gave the best views. Then suggest one realistic
goal for next month. Ask me a clarifying question if needed.
```

### Spot the pattern

```text
Looking at these entries, what patterns do you notice about when I enjoyed a
session most? Consider weather, Moon, gear, and time of night. Do not invent
data; if the sample is too small, say so.
```

## Verification

### Build a fact-check plan

```text
Here is a claim: "[claim]".

Identify the claim type, name the two best official sources to check, and give
me the exact search terms or page. Tell me which details (date, time zone,
latitude, epoch, units) could make a correct fact wrong for my situation. Do
not answer the claim yourself.
```

### Check a citation

```text
You gave me this source: [URL or citation]. Without assuming it is correct,
tell me how I can verify that it exists, that it is current, and that it
actually supports the claim. If you are not certain the source exists, say so.
```

### Compare two answers

```text
I have two answers to the same astronomy question. Help me compare them
factually: list where they agree, where they differ, and what source would
settle each difference. Do not pick a winner without evidence.

Answer A: [paste]
Answer B: [paste]
```

## Learning and teaching

### Explain it like a friend

```text
Explain [concept] like a friend would: warm, plain English, no condescension.
Use one everyday analogy and one real astronomy example. Then ask me one
question to check my understanding.
```

### Quiz me

```text
Ask me five beginner questions about [topic]. One at a time. After each answer,
tell me what I got right, gently correct what I missed, and give a one-sentence
explanation. Do not move on until I answer.
```

### Teach a club or family group

```text
Create a 15-minute beginner sky tour for [month] in [region] for [audience].
Include three naked-eye objects, one binocular object, and a short safety note
about light and the Sun. Keep it conversational and printable.
```

## Accessibility and formatting

### Large print

```text
Reformat this checklist for large-print printing: short lines, clear headings,
no dense paragraphs, and room to write. Keep all the content.
```

### Audio script

```text
Turn this lesson into a friendly five-minute audio script I can read aloud.
Use short sentences and natural pauses. Do not add facts that are not in the
original.
```

### Phone-friendly summary

```text
Summarize this lesson for someone reading on a phone in the dark: five short
bullets, no tables, and one thing to try tonight.
```

## A final prompt habit

End important sessions with:

```text
What are the three biggest uncertainties in what you just told me, and where
should I verify each one?
```

That one question turns a confident answer into a checklist. It is the habit
that makes AI genuinely useful for a careful observer.

Next: [Glossary](08-glossary.md)
