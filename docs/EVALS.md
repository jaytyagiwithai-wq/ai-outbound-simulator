# Evals

This repo starts with deterministic evals because they are easy to read, run, and argue with. That is useful early on, before adding model calls that can make failures harder to pin down.

## Current eval targets

- Reply intent classification
- Policy decisions under edge cases
- Simulation determinism

## Useful next evals

- False-positive interested replies
- Unsafe claims in generated copy
- Over-follow-up risk after repeated opens
- Human handoff precision
- Meeting outcome per 1,000 sends

## Why evals matter

An outbound system should not optimize for "more messages." It should care about qualified outcomes, bad sends avoided, ignored follow-ups reduced, and clean handoff when a person should take over.
