# /develop - Full-stack Development Orchestrator

Orchestrate development tasks across infrastructure, backend, and frontend layers using the agent hierarchy.

## Usage
```
/develop <task description>
```

## Tools

This skill uses the following tools:

### Core Tools
- `Read`, `Write`, `Edit` - File operations (with automatic validation)
- `Glob`, `Grep` - Codebase search
- `Bash` - Command execution (pnpm, git, etc.)
- `Task` - Sub-agent delegation
- `Skill` - Invoke specialized skills (e.g., marketing-copywriter)

### Hooks (Automatic)
- `PostToolUse` - Runs after every tool call for validation and logging
- `SessionStart` - Initializes context tracking
- `SessionEnd` - Generates session report

### MCP Tools (via .mcp.json)

**Supabase MCP** - Infrastructure layer operations:
- Query database schema
- Manage RLS policies
- Generate TypeScript types
- Execute migrations

**shadcn MCP** - Frontend layer operations:
- Add new components: `npx shadcn@latest add <component>`
- List available components
- Check component dependencies

**GitHub MCP** - Version control:
- Create issues for follow-up tasks
- Check PR status
- Review workflow runs

**Vercel MCP** - Deployment:
- Check deployment status
- Preview environment URLs
- Environment variable management

## Behavior

1. **Analyze Task** - Determine which layers are required (infrastructure → backend → frontend)
2. **Plan Execution** - Create dependency-ordered subtasks for each layer
3. **Delegate** - Route to layer orchestrators which further delegate to specialized sub-agents
4. **Validate** - Automatic post-tool-use validation via hooks:
   - Content validation (escaping, syntax)
   - ESLint auto-fix on TypeScript/JavaScript writes
   - Quality gate enforcement (E-E-A-T, brand voice)
   - Token budget tracking
5. **Synthesize** - Combine results and validate cross-layer integration

## Context Window Strategy

This skill uses **delegation with minimal context passing**:

- **Main orchestrator** receives full task context
- **Layer orchestrators** receive only layer-relevant context (paths, patterns, constraints)
- **Sub-agents** receive atomic task context (single file/component scope)

### Context Boundaries

```
Level 0 (Main)     → Full project context (~2K tokens)
Level 1 (Layer)    → Layer context only (~800 tokens)
Level 2 (Sub-agent)→ Atomic task context (~400 tokens)
```

## Skills Integration

Frontend tasks delegate to specialized skills:

```
/develop (orchestrator)
├── Infrastructure Layer
│   └── Supabase MCP (schema, RLS, migrations)
├── Backend Layer
│   └── Server actions, API routes, validation
└── Frontend Layer (via skills)
    ├── frontend-dev      → Main coordinator
    ├── component-builder → React 19 components
    ├── styling-expert    → Tailwind 4 + tokens
    ├── animation-specialist → Framer Motion
    ├── shadcn-integrator → UI components
    └── testing-specialist → Component tests
```

## Examples

```
/develop Add user profile page with avatar upload
/develop Create vehicles table with RLS and CRUD API
/develop Implement dark mode toggle across dashboard
```

## Output

Reports completed work by layer, files modified, and integration status.
