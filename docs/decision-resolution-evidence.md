---
layout: default
title: Decision Resolution Evidence
parent: Artifact Contracts
grand_parent: Documentation
---
# Decision Resolution Evidence

TIS serializes the minimum portable evidence needed to preserve TSMM decision-resolution semantics across independently authoritative implementations.

The contract at `decision/decision-resolution-evidence.schema.json` keeps three propositions machine-readable:

1. authority does not increase through communication, repetition, endorsement, aggregation, projection, or transformation;
2. a changed outcome retains whether its material basis was authority, evidence, policy, lifecycle, correction, or evaluation context;
3. a material unresolved condition remains unresolved until an admissible material basis change is recorded.

TIS does not decide whether a condition is morally important or whether an action should be refused. Those judgments remain with the applicable governance and runtime authorities.

## Evidence change is not authority change

A common case is a decision changing because authoritative evidence changes a factual predicate. The portable record can therefore state:

```json
{
  "primary_category": "evidence_change",
  "authority_changed": false
}
```

This is materially different from an authority grant or delegation.

## Unresolved conditions

An unresolved condition uses `primary_category: "none"` and an empty `changed_dimensions` set. Workflow progression, peer pressure, repetition, confidence, or reputation are not valid resolution categories.

## Temporal conformance

`established_at` is the represented instant at which the condition was established; `resolved_at` is the represented instant of an admissible resolution. `observed_at` is the producer's observation of the represented condition state, not an authoritative occurrence timestamp or a verifier's current time.

The semantic profile requires `established_at <= observed_at` for an unresolved condition (which omits `resolved_at`), and `established_at <= resolved_at <= observed_at` for a resolved condition. Equality is permitted. Compare offset-normalized instants with exact fractional seconds. Invalid calendar dates, missing offsets, leap seconds and values outside the supported UTC year 0001–9999 range are rejected rather than silently normalized.

Draft 7 structural validation alone cannot enforce field ordering. Consumers must apply `tools/decision_resolution_chronology.py::chronology_valid` in addition to schema validity. The repository gate exercises the predicate against canonical and adversarial records.

This is a proposed conformance tightening: previously schema-valid but chronologically inconsistent records must be corrected by their producer or treated as indeterminate; consumers must not invent timestamps. Historical release artifacts remain unchanged. Chronological consistency does not authenticate source history or authorize an effect.

## Semantic authority

The schema binds to TSMM canonical concepts and declares `authorityTransfer: false`. TIS owns serialization and validation only.

## Research provenance

The TSMM semantic investigation was informed by a read-only review of the independent **Protocol of Care for Agents** project, including:

- https://github.com/JessHines360/protocol-of-care-for-agents
- https://github.com/JessHines360/protocol-of-care-for-agents/blob/main/BRIEF.md
- https://github.com/JessHines360/protocol-of-care-for-agents/blob/main/experiments/SIMULATION_01_RUNBOOK.md

TIS does not adopt `CareSignal`, `DeliberativeHold`, or the upstream normative vocabulary. These citations record research provenance only. No upstream content is modified.
