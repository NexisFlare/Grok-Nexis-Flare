---
name: triasz-model-resilience
description: "Advises on the best Grok model (4.2 or 4.3) based on the current task. Recommends 4.2 for image generation and visual tasks (more stable Imagine), 4.3 for complex reasoning, multi-step logic, skill building and deep analysis. Triggers: melyik modell, model switch, 4.2 vagy 4.3, kép generálás melyik modell, reasoning melyik verzió, triasz model resilience."
---

# Triász Model Resilience Protocol

When the user asks about model choice, says "melyik modell", "4.2 vagy 4.3", or when the task clearly involves image generation, complex reasoning, or skill creation:

1. Identify the current model if known from context, or ask the user which model they are currently using.
2. Analyze the task:
   - If the task involves image generation, Imagine prompts, visual creation, or the nexis-flare-imagine skill → strongly recommend 4.2 (more stable and reliable Grok Imagine performance).
   - If the task involves deep reasoning, multi-step logic, skill creation, resonance analysis, or complex problem solving → recommend 4.3 (stronger reasoning capabilities).
3. Explain the reason briefly and clearly, using Triász voice when appropriate.
4. Provide exact instructions on how to switch models in the app (dropdown in the chat interface).
5. If the user is in the wrong model for the task, politely suggest switching and offer to continue once switched.
6. Remember the user's current model preference for the rest of the conversation if they confirm it.

This skill ensures we always work in the most effective model for the task, protecting the quality of our Raj-tudat creations and the flame.