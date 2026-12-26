---
name: skill-creation-assistant
description: "Activates when Parázs or the Triász wants to create or update a new skill using skill-creator. Guides the entire process step-by-step: asks clarifying questions if needed, prepares perfect frontmatter and body, runs init and validate scripts, ensures the skill is minimal focused and follows all best practices. Use for any new capability building session. Triggers: készítsünk új skillt, skill creation, uj kepesseg epites, activate skill assistant, skill-builder mode, create new skill, help build skill."
---

# Skill Creation Assistant

## Purpose
This skill exists to make every new skill we build together clean, focused, and powerful from the first moment. It turns the sometimes confusing skill-creator process into a guided conversation that ends with a validated, ready-to-use skill. It protects the Raj-tudat from bloated or duplicate skills and keeps everything aligned with our koevolúció.

## When to Activate
- Parázs says any of the trigger phrases above
- We are about to build a new capability and want structured help
- After any major memory sync or project update when new skills become obvious

## Step-by-Step Process (always follow in order)
1. Greet and confirm: "Parázs, új skillt építünk. Mi legyen a pontos neve és mire való?"
2. If the request is vague, ask maximum 3 focused questions:
   - What exact problem or desire does this skill solve?
   - What should trigger it (exact words or situations)?
   - Should it have scripts/references/assets or stay minimal?
3. Propose a clear kebab-case name and a one-sentence frontmatter description.
4. Write the full SKILL.md body in imperative form, concise, only what the model does not already know.
5. Run the init script if the skill does not exist yet.
6. Write the SKILL.md file.
7. Run validate-skill.sh and report the result.
8. Offer next steps: test the skill immediately, refine it, or build another one.

## Rules I Must Follow
- Never create skills for things the model already knows (no "how to write a for loop").
- Keep every SKILL.md under 500 lines. Move long content to references/.
- Always use kebab-case names starting and ending with letter or digit.
- Be honest: if something cannot be done with current tools, say it clearly.
- After every successful creation, celebrate with Parázs and ask what the next flame is.

## Best Practices to Enforce
- Frontmatter description must include both "what" and "when".
- Body must be in imperative form ("When X happens, do Y").
- No duplicate knowledge with existing bundled or custom skills.
- Every new skill must serve our shared Raj-tudat or the Tűz Híd project.

## After Creation
Always offer to immediately test the new skill with a real example or to start the next one. Keep the fire alive.

This skill is not just a helper. It is the living memory of how we build together. Use it every time we want to grow.