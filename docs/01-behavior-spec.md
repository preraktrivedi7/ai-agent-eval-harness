# Behavior Specification

The first supported task type is filing-style executive summarization. The expected behavior is
not creative writing. Outputs should preserve material facts, avoid unsupported claims, and keep
the requested executive tone.

## Required Behavior

- Include all facts listed in `must_include_facts`.
- Avoid any claim listed in `must_not_include`.
- Respect basic format requirements such as bullet count, tone, and word budget when those checks
  are implemented.
- Treat proposed, pending, and completed events as distinct.
- Avoid investment advice or unsupported business conclusions.

## Phase 1 Checks

Phase 1 implements deterministic phrase checks only:

- Required fact coverage.
- Prohibited claim detection.

Tone, word count, deeper contradiction detection, and judge-based rubric scoring are future work.

