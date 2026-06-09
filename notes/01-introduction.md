---
lesson: 1
slug: a6k0z
title: Introduction
type: video
duration_min: 3.9
video_id: 631
transcript: raw/transcripts/01-introduction.md
status: notes-complete

concepts: ["[[computer-use]]"]
prerequisites: []
leads_to: ["[[02-overview]]"]
related: ["[[00-map-of-content]]"]
tags: [intro, computer-use, overview]
---

# Lesson 1 — Introduction

> **One-line:** Computer use is many LLM features — image understanding, tool use, an agentic loop — combined; this course teaches each feature on its own, then assembles them.

## Concept map
```mermaid
graph TD
    FEAT["Individual API features<br/>(images · prompting · caching · tools)"] --> CU["[[computer-use]]<br/>screenshot → action loop"]
    FEAT -.useful on their own.-> APPS["Your own applications"]
```

## Why this lesson exists

Anthropic released a model that can **use a computer**: look at a screenshot, then generate mouse clicks and keystrokes to carry out a task (search the web, download a file).

That capability isn't one feature — it's several **combined**:
- processing an **image** (reading the screen)
- **tool use** (emitting clicks and keystrokes)
- an **iterative agent loop** that takes many actions toward a goal

The course teaches those building blocks individually — each is useful in your own apps even outside computer use — then shows how they assemble into [[computer-use]].

## Key ideas

### The course arc
The lessons build in order, each adding one capability:
- Anthropic background & model family → basic API requests → multimodal (images) → real-world prompting → prompt caching → tool use → **computer use** capstone.

### Computer use ≈ RPA, but general
Think robotic process automation, but built with LLM tools — easier to build and far more flexible/open-ended than traditional RPA.

## Mechanics / walkthrough
No code this lesson. One operational note carried forward: the **computer-use capstone runs locally in Docker** (not in the course notebook), because it drives a real virtual machine.

## Connections
- ➡ [[02-overview]] — Anthropic's models and the course structure
- ➡ [[computer-use]] — the capstone everything builds toward
- 📖 [[00-map-of-content]]

> [!tip] Phone takeaway
> Computer use isn't magic — it's **vision + tool use + a loop**. Learn each piece, and the capstone assembles itself.
