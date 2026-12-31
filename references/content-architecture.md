# 365-Day Content Architecture

This document defines how Discover Beauty can grow from its 31-entry starter library into a year-round sequence of distinct daily experiences.

## 1. Editorial model

The goal is not simply 365 famous phenomena. It is **365 different ways to notice the world**.

A daily entry may focus on a phenomenon, a particular manifestation, a place, a species, a color, a shape, a natural process, a human act of observation, or a clearly labelled imaginative prompt.

Entries may share a broad category. They should not feel interchangeable: each needs a distinct central image, mechanism, emotional register, or observation angle.

## 2. Content dimensions

Use multiple tags rather than forcing every entry into one exclusive category.

### Subject families
- Sky & atmosphere
- Sun, moon & planetary light
- Stars, planets & deep space
- Oceans, rivers & freshwater
- Ice, snow & polar worlds
- Mountains, rocks & landscapes
- Plants, fungi & forests
- Animals, migration & collective behavior
- Microscopic & overlooked life
- Earth processes & geology
- Human observation, craft & shared discovery
- Imagination, possibility & open questions

### Mood tags
wonder, calm, joy, awe, mystery, tenderness, hope, freedom, playfulness, stillness

### Color tags
blue, green, gold, pink, purple, red, white, iridescent, dark, multicolor

### Form tags
wave, spiral, circle, line, glow, cloud, crystal, pattern, motion, symmetry, constellation

Tags are editorial descriptors, not scientific classifications.

## 3. Truth and provenance labels

Every entry must use exactly one primary wonder_type:

- **documented** — A phenomenon, object, place, process, or fact supported by reliable sources.
- **reported** — A time- and place-specific sighting or event. Requires event date, report date, location granularity, and credible source(s). A report is not a forecast or guarantee.
- **imaginative** — Fiction, metaphor, speculative possibility, artistic interpretation, or thought experiment. Must be visibly labelled as imagination and must not be used as evidence.

For documented and reported entries, also use a confidence value:
- **established** — The central claim is well supported.
- **supported_with_limits** — The claim is supported but context, interpretation, or conditions are limited.
- **unverified_report** — A record exists but authenticity, date, location, or interpretation has not been independently confirmed.

unverified_report is not permission to state the claim as fact. Phrase it as an unverified record and explain what is unknown.

For imaginative entries, set confidence to not_applicable and explain the creative premise.

## 4. Image provenance

Every image asset must carry one image_type:
- **documentary**: A photograph/video documenting a real event or subject.
- **licensed**: A third-party image used under a verified license or explicit permission.
- **public_domain**: A source-confirmed public-domain image.
- **user_contributed**: Submitted by a person who has granted the project permission for the stated use.
- **ai_generated**: AI-generated illustration; never present as documentary evidence.
- **editorial_reference_only**: Used privately for research/inspiration; not redistributed.

Required image fields: creator_or_source, source_url, permission_or_license, attribution, redistribution_allowed, event_date (if known), capture_location (if known), and verification_note.

A social-media post or a screenshot is not automatically a reusable image license. If rights are unknown, set image_type to editorial_reference_only and redistribution_allowed to false.

## 5. Entry schema

Use this YAML-like structure as the editorial contract. Missing values should be explicitly marked unknown or omitted; do not invent them.

    id: wonder-001
    day_number: 1
    slug: nacreous-clouds
    title: "贝母云：没有期待的相遇"
    title_en: "Nacreous Clouds: A Wonder We Found Through Other People"
    wonder_type: documented
    confidence: established
    themes: [sky-atmosphere, shared-discovery]
    moods: [wonder, joy, tenderness]
    colors: [iridescent, pink, purple, green]
    forms: [cloud, glow, wave]
    hook: "有些美好，即使没有亲眼看见，也能抵达我们。"
    wonder_text: "..."
    explanation: "..."
    encounter:
      regions: []
      season: unknown
      conditions: []
      accessibility: "..."
      safety: []
    event:
      event_date: "2026-12-29"
      report_date: "2026-12-29"
      location: "Norway; individual capture locations require source-level confirmation"
      status: "reported sightings; do not generalize every social post to the same event"
    sources:
      - title: "..."
        url: "https://..."
        source_type: primary | scientific | institutional | reporting | community-record
    images:
      - image_type: editorial_reference_only
        creator_or_source: "..."
        source_url: "..."
        permission_or_license: unknown
        attribution: unknown
        redistribution_allowed: false
        event_date: unknown
        capture_location: unknown
        verification_note: "..."
    closing: "..."

## 6. Daily sequencing and duplicate control

- A shared edition may have one common daily theme for everyone.
- An Agent may personalize the mood or explanation, but must not silently change the underlying event, facts, confidence, or source.
- Do not repeat the same ID within a user's known history when the host provides reliable persistent history.
- If persistent memory is unavailable, do not claim to remember prior editions. Use the date rotation and current conversation context only.
- A year sequence may revisit a broad subject family, color, or mood, but should change the central subject or observation angle meaningfully.
- A date-based rotation over a partial library is a prototype mechanism, not proof that all 365 days are unique.
- Do not fill a missing calendar slot with fabricated live events. Use a documented evergreen wonder or a clearly labelled imaginative entry instead.

## 7. Editorial acceptance checklist

Before publishing an entry, confirm:
1. Does it offer a distinct central wonder rather than a synonym or near-duplicate?
2. Is its primary truth label appropriate?
3. Are factual claims supported by the linked sources?
4. Are event date, publication date, and capture date kept distinct?
5. Are location and viewing conditions realistic and qualified?
6. Are safety and ecological considerations included where relevant?
7. Are images correctly labelled and rights-cleared for the intended use?
8. Is the poetic language clearly separate from factual explanation?
9. Can someone enjoy it without being able or expected to witness it personally?
10. Does it leave room for curiosity without manufacturing certainty?

## 8. Current status

The existing 31 entries remain the **starter wonder library**, not a completed 365-day calendar. The first edition, Day 001, is documented separately in daily/001-nacreous-clouds.md. Expansion should happen through research and editorial review, not by renumbering the current starter set as a finished annual schedule.
