# Marketing Copywriter → Frontend Dev Handoff Protocol

## Overview

This document defines the structured handoff protocol between the **marketing-copywriter** skill and **frontend-dev** agents to ensure safe, error-free content integration.

## Problem Statement

**Previous Issue**: Marketing content with unescaped apostrophes/quotes caused syntax errors when written directly to TypeScript/JSX files.

**Example Failure**:
```typescript
// ❌ BROKEN - Unescaped apostrophe
const headline = "It's time to dominate your market";
// SyntaxError: Unexpected token

// ❌ BROKEN - Mixed quotes
const cta = 'Click "Scan Your PMA" to start';
// SyntaxError: Unexpected token
```

## Solution: JSON-Based Handoff

Instead of outputting raw strings, the marketing-copywriter skill now outputs **structured JSON** following `output-schema.json`. This ensures:

1. **Automatic escaping**: JSON stringify handles all quote escaping
2. **Type safety**: Schema validation catches malformed output
3. **Clear contracts**: Each agent knows exactly what to expect
4. **Quality gates**: E-E-A-T and brand voice scores travel with content

## Output Format

```json
{
  "content_type": "landing-page | blog-post | ui-copy | ...",
  "status": "complete | partial | needs_review",
  "content": {
    "headline": "Main headline text",
    "subheadline": "Supporting text",
    "sections": [
      {
        "title": "Section title",
        "body": "Section content with any quotes, apostrophes, or special chars",
        "cta": { "text": "Button text", "url": "/route" }
      }
    ]
  },
  "validation": {
    "e_e_a_t_score": 87,
    "brand_voice_score": 92,
    "spam_compliant": true,
    "quality_gates": { ... },
    "warnings": []
  },
  "metadata": {
    "framework": "PAS | AIDA | FAB",
    "pillar": "Content pillar name",
    "target_keywords": ["keyword1", "keyword2"],
    "word_count": 156
  },
  "handoff": {
    "ready_for": "frontend-dev | human-review",
    "suggested_file_path": "/apps/marketing/content/hero.json",
    "integration_notes": [
      "Use PAS structure for layout",
      "Implement CTA with proper routing"
    ],
    "blockers": []
  }
}
```

## Handoff Workflow

### Step 1: Marketing Copywriter Generates Content

```markdown
**Skill**: marketing-copywriter
**Input**: "Create hero section copy for Market Scan feature"
**Output**: Structured JSON (see above)
```

The skill:
- Applies appropriate framework (PAS/AIDA/FAB)
- Includes E-E-A-T signals
- Uses dealer terminology
- Validates against quality gates
- **Returns JSON, not raw markdown/strings**

### Step 2: Validation Layer (Automatic via Hooks)

The `PostToolUse` hook (implemented via Claude Code skills):
- Intercepts the skill output
- Runs `validateSkillOutput()` to check:
  - Valid JSON structure
  - Required fields present
  - E-E-A-T score ≥ 80
  - Brand voice score ≥ 85
  - No quality gate failures
- **Blocks handoff if validation fails**

```typescript
// From hooks/index.ts
if (skillName === 'marketing-copywriter') {
  const validation = await validateContent(
    JSON.stringify(skillOutput),
    'skill-output'
  );

  if (!validation.passed) {
    return {
      decision: 'block',
      message: `Validation failed: ${validation.errors.join(', ')}`
    };
  }
}
```

### Step 3: Frontend Dev Consumes JSON

```typescript
// Frontend agent receives validated JSON
const copyOutput = JSON.parse(skillResult);

// Safe to use - all quotes are properly escaped in JSON
const { headline, sections } = copyOutput.content;

// Write to component using template literals (safest)
const componentCode = `
export function HeroSection() {
  return (
    <section>
      <h1>{${JSON.stringify(headline)}}</h1>
      {/* All special chars safely escaped */}
    </section>
  );
}
`;

// Or write JSON directly to content file
await writeFile(
  copyOutput.handoff.suggested_file_path,
  JSON.stringify(copyOutput.content, null, 2)
);
```

### Step 4: Post-Write Validation (Automatic via Hooks)

After any `Write` or `Edit` tool call:
- ESLint auto-fix runs on TypeScript/JavaScript files
- Content validation checks for unescaped quotes
- Syntax validation ensures balanced braces/parens
- **Blocks write if validation fails**

## Quality Gates

### Marketing Content Gates (from SKILL.md)

| Gate | Threshold | Enforced By |
|------|-----------|-------------|
| E-E-A-T Score | ≥ 80 | `hooks/content-validator.ts` |
| Brand Voice | ≥ 85 | `hooks/content-validator.ts` |
| Spam Policy | Compliant | `checkMarketingQualityGates()` |
| Valid JSON | N/A | `validateSkillOutput()` |

### Code Quality Gates

| Gate | Tool | When |
|------|------|------|
| Syntax Check | `detectBasicSyntaxErrors()` | On Write/Edit |
| ESLint Fix | `runESLintFix()` | After Write |
| Quote Escaping | `detectUnescapedQuotes()` | On Write/Edit |

## Migration Guide

### Before (Direct String Output)

```markdown
<!-- marketing-copywriter output -->
# Hero Section

**Headline**: It's time to dominate your market

**Body**: Your sales manager wastes hours checking competitor lots...

**CTA**: Scan Your PMA →
```

**Problem**: Apostrophes and quotes cause syntax errors when written to code.

### After (Structured JSON Output)

```json
{
  "content_type": "ui-copy",
  "status": "complete",
  "content": {
    "headline": "It's time to dominate your market",
    "body": "Your sales manager wastes hours checking competitor lots...",
    "cta": { "text": "Scan Your PMA", "url": "/market-scan" }
  },
  "validation": { ... },
  "handoff": {
    "ready_for": "frontend-dev",
    "suggested_file_path": "/apps/marketing/content/hero-section.json"
  }
}
```

**Solution**: JSON handles all escaping. Frontend reads JSON and uses template literals.

## Integration with /develop Command

The `/develop` command should:

1. **Invoke marketing-copywriter skill** when content is needed
2. **Receive structured JSON** (validated by hooks)
3. **Write JSON to content file** at `handoff.suggested_file_path`
4. **Pass JSON to frontend-dev agent** for component integration
5. **Monitor via /agent-status** for tracking

Example:
```typescript
// In develop command implementation
const copyResult = await invokeskill('marketing-copywriter', {
  task: 'Create hero section for Market Scan page'
});

// Hooks automatically validate the JSON output

// Write to content file
await writeFile(
  copyResult.handoff.suggested_file_path,
  JSON.stringify(copyResult.content, null, 2)
);

// Delegate to frontend-dev for component creation
await delegateToAgent('frontend-dev', {
  task: 'Create HeroSection component using content from hero-section.json',
  content_path: copyResult.handoff.suggested_file_path
});
```

## Autonomous Triggering

### How Skills Trigger Automatically

Skills **DO NOT** require `/command` invocation in the Agent SDK. They trigger based on `description` field matching:

```yaml
# From SKILL.md
description: "Senior-level marketing copywriter... Use when creating landing pages,
             blog posts, cornerstone/pillar content, product pages, email sequences..."
```

When the user says:
- "Create a landing page for Market Scan" → ✅ Auto-triggers
- "Write blog post about competitive intelligence" → ✅ Auto-triggers
- "Generate UI copy for the alerts feature" → ✅ Auto-triggers

### How Sub-Agents Trigger

Sub-agents (implemented as Claude Code skills) trigger via:

1. **Main orchestrator** receives task
2. **Analyzes required layers** (frontend/backend/infrastructure)
3. **Delegates to layer orchestrator**
4. **Layer orchestrator routes to appropriate sub-agent**

```typescript
// Conceptual orchestration flow (handled by Claude Code skills)
const layers = analyzeTaskLayers(task);  // Returns ['frontend', 'backend']
const decomposed = decomposeTask(task);   // Breaks into subtasks

// Execute in order: infrastructure → backend → frontend
for (const subtask of decomposed) {
  await delegateToLayerOrchestrator(subtask.layer, subtask);
}
```

## Context Window Strategy

From `CLAUDE.md`:
```
Level 0 (Main)     → Full project context (~4K tokens)
Level 1 (Layer)    → Layer context only (~2K tokens)
Level 2 (Sub-agent)→ Atomic task context (~1.2K tokens)
```

**Why JSON matters**: Structured output is more token-efficient than prose. The hooks system tracks token consumption via `context-manager.ts`.

## Monitoring with /agent-status

Once hooks are integrated, run:

```bash
/agent-status

Active Tasks
────────────
[in_progress] task_abc123_0002
  └─ frontend/component (3.2s)
      Creating HeroSection with marketing copy

Completed (last 5)
──────────────────
[completed] task_abc123_0001 - marketing-copywriter skill
  └─ Output: /apps/marketing/content/hero-section.json
  └─ Validation: E-E-A-T 87, Voice 92 ✓
  └─ Context: 423 tokens | Duration: 5.1s
```

## References

- **Output Schema**: `.claude/skills/marketing-copywriter/output-schema.json`
- **Skill Definition**: `.claude/skills/marketing-copywriter/SKILL.md`
- **Skills Directory**: `.claude/skills/` (validation and orchestration via Claude Code skills)
- **Agent SDK Docs**: https://platform.claude.com/docs/en/agent-sdk/skills

---

**Last Updated**: December 26, 2025
**Status**: Ready for implementation
