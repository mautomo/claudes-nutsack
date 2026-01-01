# /explore - Context-Efficient Codebase Exploration

Search and understand the codebase without consuming excessive context window.

## Usage
```
/explore <query>
/explore --deep <query>
/explore --layer <frontend|backend|infrastructure> <query>
```

## Tools

### Core Tools
- `Glob` - Pattern-based file discovery
- `Grep` - Content search with regex
- `Read` - Targeted file reads with line offsets
- `Task` - Spawn sub-agent for deep exploration

### MCP Tools

**Supabase MCP** - Database exploration:
- List tables and columns
- View RLS policies
- Check foreign key relationships

**GitHub MCP** - Repository context:
- Recent commits for file history
- PR descriptions for change context
- Issue references

## Context Window Strategy

This skill uses **progressive disclosure** to minimize context consumption:

### Phase 1: Index Scan (~200 tokens)
- Glob patterns to find candidate files
- Returns file paths only, no content

### Phase 2: Signature Scan (~500 tokens)
- Grep for exports, function signatures, type definitions
- Returns structural information, not implementation

### Phase 3: Targeted Read (~800 tokens per file)
- Only read files confirmed relevant
- Use line offsets to read specific sections

### Phase 4: Deep Dive (on-demand)
- Full file read only when explicitly requested
- Cross-reference with dependencies

## Search Strategies

### Quick Search (default)
```
/explore Button component
→ Glob: **/button*.tsx, **/Button*.tsx
→ Grep: export.*Button
→ Returns: file paths + export signatures
```

### Deep Search
```
/explore --deep authentication flow
→ Multi-pattern search across auth, login, session
→ Traces imports/exports across layers
→ Returns: architectural overview
```

### Layer-Scoped Search
```
/explore --layer infrastructure RLS policies
→ Searches only /packages/db, /supabase
→ Returns: policy definitions and table relationships
```

## Codebase Index

Maintains lightweight index for:
- `/apps/dashboard/src` - Dashboard app
- `/apps/marketing/src` - Marketing site
- `/packages/ui` - Shared components
- `/packages/db` - Database layer
- `/.claude/skills` - Development skills

## Output Format

```
Found: 3 files
─────────────────
packages/ui/src/components/button.tsx
  ├─ export: Button (React.FC)
  ├─ export: buttonVariants (cva)
  └─ uses: @/lib/utils

apps/dashboard/src/components/ui/button.tsx
  └─ re-exports from @repo/ui

packages/db/queries/users.ts
  ├─ export: getUser
  └─ export: updateUser
```
