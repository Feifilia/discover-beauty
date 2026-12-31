# Discover Beauty v1.0.0 — Release notes draft

**Release target:** 2027-01-01  
**Tag:** v1.0.0  
**Status:** Draft — GitHub structure/link CI has passed on preceding commits; real host installation tests remain outstanding. Publish only after the manual release gate is satisfied.

## What this release delivers

Discover Beauty is an open Agent Skill that offers one small moment of wonder from nature, the living world, Earth, the sky, and the cosmos.

- The Morning Letter experience: one hero moment, a short explanation, and optional deeper discovery.
- A 31-entry starter library and the Day 001 nacreous-clouds origin story.
- Clear labels for documented, reported, and imaginative content.
- Editorial, scientific accuracy, viewing-condition, safety, and image-rights guidance.
- Installation guidance for supported Agent Skills environments.
- No API key, server, database, or runtime dependency for the core instruction-only experience.

## Important limitations

- This is not a completed 365-day calendar.
- The Skill does not independently schedule or send messages.
- Automatic 7:30 AM local delivery requires a host agent with scheduled-task support and a task configured by the user.
- Standalone skill support varies by client. ChatGPT web/mobile distribution requires a compatible plugin package; this repository alone is not a ChatGPT web/mobile install button.
- Community accounts, uploads, feeds, and persistent user history are not included.

## Before publishing

- [ ] Run python3 scripts/validate_skill.py successfully.
- [ ] Complete the platform-by-platform checks in [TESTING.md](TESTING.md); mark only hosts actually tested as supported.
- [ ] Confirm the skill is discoverable in Codex.
- [ ] Confirm `/discover-beauty` is discoverable in Claude Code.
- [ ] Upload and pass review in Claude web and ChatGPT desktop Skills where eligible.
- [ ] Trigger both acceptance prompts on every platform claimed as tested.
- [ ] Confirm the bundled references are accessible on each claimed platform.
- [ ] Confirm supporting reference files are accessible to the agent.
- [ ] Confirm repository and file-level licenses are accurate.
- [ ] Review image rights and all external source links.
- [ ] Create the v1.0.0 tag and GitHub Release from the tested commit.
