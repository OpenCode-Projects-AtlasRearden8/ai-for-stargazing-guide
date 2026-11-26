# Astrophotography Basics

Astrophotography has a reputation for being expensive and complicated. It can
be. It can also be as simple as putting a phone on a small tripod and taking a
photo of the Moon. This lesson starts at the simple end and adds one piece at a
time.

The goal is not to match the Hubble Space Telescope. The goal is to make an
image that surprises you and teaches you something about the sky.

## Three honest starting points

**1. Phone on a tripod (or a beanbag).**
You can photograph the Moon, bright planets as points of light, constellations,
and star trails. Use night mode if it exists, tap to focus on a bright star,
and use a 3-second or 10-second timer so the phone settles. Avoid digital zoom;
it usually makes things worse.

**2. Camera on a tripod.**
Any DSLR or mirrorless camera with manual controls is enough for wide-field
Milky Way shots and star trails. A kit lens at its widest setting works.

**3. Camera on a tracking mount.**
A motorized mount follows the stars and allows longer exposures. This is where
nebulae and galaxies start to appear. It is also where the budget and the
learning curve grow. You do not need this to begin.

A small telescope can be added to any of these, but the mount matters more than
the tube for deep-sky photos. A steady, simple setup beats an overloaded one.

## The exposure triangle, in the dark

Three settings control how much light you collect:

- **Aperture** — how wide the lens opens. A lower f-number lets in more light.
  An f/2.8 lens collects more than an f/5.6 lens.
- **Shutter speed** — how long the sensor is exposed. Longer gathers more light
  but lets stars trail as the Earth turns.
- **ISO** — how much the camera amplifies the signal. Higher ISO brightens the
  image but adds noise. It does not create more light.

There is no single correct combination. Start somewhere reasonable and adjust.

A common wide-field starting point:

```text
Lens: 18–24 mm
Aperture: widest (often f/3.5 or f/4)
Shutter: 10–20 seconds
ISO: 1600–3200
Focus: manual, on a bright star, using live view
Format: RAW if your camera supports it
```

For the Moon, the opposite is true: it is very bright. Start around ISO 100,
f/8, and 1/125 second, then adjust. A full Moon can be photographed handheld in
a pinch, but a tripod gives you a sharper result.

## The star-trailing rule

Stars move because the Earth turns. A rough guide for the longest exposure
before trailing becomes obvious is:

```text
Maximum seconds ≈ 500 ÷ (focal length × crop factor)
```

Examples:

- 20 mm on a full-frame camera: about 25 seconds.
- 20 mm on a 1.5× crop sensor: about 16 seconds.
- 50 mm on a full-frame camera: about 10 seconds.

Modern high-resolution sensors often show trailing sooner, so many people use a
"200 rule" or simply test. The rule is a starting point, not a law. If the stars
look like little dashes, shorten the exposure.

## Star trails on purpose

Star trails are beautiful and forgiving. Put the camera on a tripod, point it
at Polaris (northern hemisphere) or the southern celestial pole, and take many
short exposures over 30 to 90 minutes. Stack them later, or use a camera's
built-in interval timer. The result is a set of arcs showing the Earth's
rotation.

## Stacking: why one photo is not the whole story

A single deep-sky exposure is usually noisy and faint. Stacking combines many
short exposures to improve the signal-to-noise ratio.

A simple workflow:

1. Take 20–50 light frames of the same target with the same settings.
2. Take **dark** frames with the lens cap on, at the same exposure and ISO.
3. Take **flat** frames of an evenly lit surface to correct vignetting and dust.
4. Take **bias** frames (very short exposures with the cap on) if your software
   asks for them.
5. Stack in free software such as DeepSkyStacker, Siril, or Sequator.
6. Stretch and color-correct in Siril, GIMP, or another editor.

You do not need all of this on night one. Start with lights and darks. Add the
rest when you are curious.

## Tracking and polar alignment

A tracking mount moves to cancel the Earth's rotation. To do that well, it
needs to be aligned with the celestial pole.

- In the northern hemisphere, that is near Polaris.
- In the southern hemisphere, use the Southern Cross and the octant method, or
  a mount with a polar scope.
- Many beginner mounts have a simple "one-star" or "brightest star" alignment
  that is good enough for visual use and short exposures.

If your stars are round in the center but stretched at the edges, that is often
field rotation or lens coma, not necessarily bad alignment. Ask AI to help you
diagnose, then check your mount manual.

## Planetary and lunar imaging

Planets and the Moon are bright, so the technique is different:

- Use a high frame rate ("lucky imaging") and record a video.
- Keep exposures short to freeze atmospheric turbulence.
- Stack the best frames in software such as AutoStakkert! or Registax.
- A smartphone held to the eyepiece can work for the Moon with a little
  patience and a steady hand.

Planetary imaging rewards good "seeing" more than a big budget. A steady night
with a modest scope can beat a fancy scope on a wobbly night.

## What to shoot first

| Target | Gear | Difficulty | Notes |
| --- | --- | --- | --- |
| Moon | Phone or camera + tripod | Easy | Start here |
| Constellations | Phone or camera + tripod | Easy | Include a foreground for scale |
| Star trails | Camera + tripod | Easy | Patience, not precision |
| Milky Way | Camera + tripod, dark sky | Medium | Wide lens, short exposures |
| Orion Nebula | Camera + tracker | Medium | Bright and forgiving |
| Andromeda | Camera + tracker | Medium | Large; a wide lens helps |
| Planets | Telescope or long lens | Medium | Video, then stack |

## A realistic first-night checklist

- Battery charged, memory card empty.
- Tripod steady, nothing dangling.
- Lens cloth and a red light.
- Manual focus set on a bright star.
- Image stabilization off when on a tripod.
- Shoot RAW if possible.
- Take a test frame, zoom in, and check focus.
- Note the time, target, and settings.

The printable
[Astrophotography Checklist](../checklists/astrophotography-checklist.md) has
room for your settings.

## Ask AI for starting settings, then test

```text
You are a patient astrophotography mentor.

Context: I have a [camera model] with a [lens] on a fixed tripod. I want to
photograph [target] from a Bortle 5 location in [month]. I am a beginner.

Task: Give me a starting exposure, aperture, ISO, and focus method. Explain
what each setting does and what I should change first if the image is too dark
or the stars are trailed.

Constraints: Plain English. No gear shopping. Tell me which facts to verify in
my camera manual or with a test exposure.
```

Test the settings. Change one thing at a time. Write down what happened. That
is how you learn your own camera, which no chatbot can do for you.

## Editing without overdoing it

Beginner edits often go too far: crushed blacks, neon colors, halos around
stars. Aim for a natural look.

- Stretch gently to reveal faint detail.
- Keep the background sky slightly gray, not pure black.
- Avoid heavy noise reduction that smears stars.
- Save a copy of the original files.

The best edit is the one that makes you say "that is what it felt like," not
"that is what a filter preset looks like."

## A word on dark skies and courtesy

Good astrophotography is easier in a dark sky, and dark skies are a shared
resource. Use dim red light, avoid shining white light at other observers, and
follow local rules for parks and observatories. If you photograph a public
event, ask before including people or private property.

## Exercise: your first three photos

1. Photograph the Moon with whatever you have.
2. Take a 15-second wide-field photo of a constellation.
3. Take a series of 30 short exposures and stack them, or take a 30-minute star
   trail sequence.

Compare the three. Write one sentence about what you would try next time.

Next: [Keeping an Observation Log](05-keeping-an-observation-log.md)
