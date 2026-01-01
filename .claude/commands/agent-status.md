# /agent-status - Agent Activity Monitor

> **Note:** This command monitors Claude Code Task tool usage. The original agent SDK infrastructure has been replaced with simpler MD-based skills in `.claude/skills/`.

View active and completed agent tasks with context consumption metrics.

## Usage
```
/agent-status
/agent-status --active
/agent-status --history
/agent-status <task-id>
```

## Tools

### Core Tools
- `Read` - Access task logs
- `TaskOutput` - Monitor background task status

## Purpose

Provides visibility into:
- Which agents are currently executing
- What context each agent consumed
- Cross-layer dependencies being resolved
- Task completion status

## Context Window Tracking

Each agent reports:
```
Task ID: task_abc123_0001
Agent: frontend/component
Status: completed
Context Used: 847 tokens
  - Project context: 200
  - Layer context: 347
  - File reads: 300
Duration: 12.3s
Artifacts: 2 files created
```

## Aggregated View

```
/agent-status

Active Tasks
────────────
[in_progress] task_abc123_0002
  └─ backend/server-actions (3.2s)
      Creating updateUserProfile action

Completed (last 5)
──────────────────
[completed] task_abc123_0001 - frontend/component
  └─ Created: ProfileCard.tsx, ProfileCard.test.tsx
  └─ Context: 847 tokens | Duration: 12.3s

[completed] task_abc122_0004 - infrastructure/schema
  └─ Modified: /packages/db/types/database.types.ts
  └─ Context: 523 tokens | Duration: 8.1s

Session Totals
──────────────
Total Context: 4,231 tokens
Active Agents: 1
Completed Tasks: 12
```

## Task Details

```
/agent-status task_abc123_0001

Task: task_abc123_0001
──────────────────────
Parent: main-orchestrator
Agent: frontend/component
Layer: frontend

Input Context (847 tokens)
├─ Project context: 200 tokens
├─ Tech stack: 150 tokens
├─ Layer patterns: 197 tokens
└─ File reads: 300 tokens
   └─ packages/ui/src/components/card.tsx (300)

Output
├─ apps/dashboard/src/components/profile-card.tsx (created)
├─ apps/dashboard/src/components/profile-card.test.tsx (created)
└─ Cross-layer ref: db/types → ProfileType

Execution Log
├─ 00:00.0 - Received delegation from frontend-orchestrator
├─ 00:02.1 - Read existing Card component for patterns
├─ 00:05.4 - Generated ProfileCard component
├─ 00:09.2 - Generated test file
└─ 00:12.3 - Completed, returned artifacts
```

## Integration

Works with `/develop` skill to track orchestrated tasks.
Logs stored in memory during session, cleared on exit.
