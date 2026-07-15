# Dexter Health — Safe EHR Validation Pipeline (Proof of Concept)

A small, runnable proof of concept demonstrating one approach to handling a specific reliability risk in voice-to-EHR pipelines: an LLM returning an ambiguous value for a safety-critical field.

## Problem

Voice-to-structured-data pipelines can occasionally produce ambiguous outputs.

For example, instead of returning a clean boolean value (`true` / `false`) for a symptom alert, an LLM may generate something like:

```text
"yes_very_high"
```

Automatically guessing the intended value for a clinical safety field introduces unnecessary risk. An incorrect assumption becomes part of the patient's medical record.

## Solution

This proof of concept demonstrates a simple validation pipeline that:

- Validates LLM output using a strict **Pydantic** schema.
- Automatically rejects malformed values through schema validation.
- Routes ambiguous **safety-critical fields** to a human reviewer instead of attempting automatic correction.

## Why Human Review?

It is impossible to enumerate every way an LLM might express an ambiguous value.

Rather than continually adding new parsing rules, this pipeline follows a simple policy:

> If a safety-critical field does not cleanly validate, do not guess. Ask a human to confirm before writing the value to the medical record.

This approach naturally handles both known and previously unseen failure modes.

## Current Scope

This repository is intentionally minimal.

It demonstrates:

- ✅ Schema validation using Pydantic
- ✅ Separation of safety-critical vs. non-critical validation
- ✅ Human-in-the-loop routing for ambiguous clinical fields

It does **not** include:

- Voice transcription
- Real EHR integration
- Logging
- Retry mechanisms
- Authentication
- Production deployment
- Clinical workflows

Mock data is used throughout.

## Running

```bash
pip install pydantic

python3 dexter_ehr_validation.py
```

## Motivation

I built this project to demonstrate one practical approach to improving reliability and safety in voice-to-clinical-record pipelines.

This repository is **not** intended to suggest that this represents a confirmed issue in Dexter Health's products. It is simply an exploration of one potential failure mode and a possible engineering solution.