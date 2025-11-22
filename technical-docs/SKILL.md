---
name: Technical Documentation
description: Structured approach for documenting complex technical methods, systems, and architectures with emphasis on clarity and efficiency.
---

# Technical Documentation

Use this skill when creating documentation for complex technical systems, methods, or architectures.

## When to Invoke

- Documenting a new method or algorithm (like I-SILL)
- Writing architecture documentation
- Creating technical specifications
- Explaining complex systems to different audiences
- Structuring existing scattered documentation

## Core Principles

1. **Understand before documenting**: Ensure you grasp the fundamentals
2. **Audience-appropriate depth**: Technical detail for implementers, concepts for stakeholders
3. **Structure enables understanding**: Good organization reduces cognitive load
4. **Examples over abstractions**: Concrete examples clarify complex concepts
5. **Diagrams for relationships**: Visual representations for system interactions

## Documentation Templates

### Template 1: Method Documentation (e.g., I-SILL)

```markdown
# [Method Name]

## Overview
[2-3 sentences: What problem does this solve? What's the key insight?]

## Background
### Prerequisites
- [Concept 1]: [Brief explanation or link]
- [Concept 2]: [Brief explanation or link]

### Related Work
- [Related method 1]: [How it differs]

## Method Description

### Core Concept
[The fundamental principle in 1 paragraph]

### Mathematical Formulation
[Equations with explanations of each term]

$$
[equation]
$$

where:
- $symbol_1$ = [meaning]
- $symbol_2$ = [meaning]

### Algorithm Steps
1. [Step 1]: [What and why]
2. [Step 2]: [What and why]
...

### Object-Oriented Architecture
[Class diagram or description]

```
ClassName
├── attribute1: type  # purpose
├── attribute2: type  # purpose
└── methods
    ├── method1()     # what it does
    └── method2()     # what it does
```

## Implementation

### Input Requirements
| Parameter | Type | Units | Description |
|-----------|------|-------|-------------|
| param1 | float | [unit] | ... |

### Output Specification
[What the method produces]

### Example Usage
```python
# Concrete example with real values
```

## Validation
[How to verify correct implementation]

## Limitations & Assumptions
- [Limitation 1]: [Impact and workarounds]
- [Assumption 1]: [When this breaks]

## References
1. [Citation]
```

### Template 2: System Architecture Documentation

```markdown
# [System Name] Architecture

## Purpose
[What this system does and why it exists]

## System Context
[Diagram showing system boundaries and external interactions]

```
┌─────────────────────────────────────────┐
│              External System            │
└─────────────────┬───────────────────────┘
                  │
          ┌───────▼───────┐
          │  This System  │
          └───────┬───────┘
                  │
┌─────────────────▼───────────────────────┐
│              Output/Consumer            │
└─────────────────────────────────────────┘
```

## Components

### [Component 1 Name]
**Purpose**: [Single sentence]
**Responsibilities**:
- [Responsibility 1]
- [Responsibility 2]

**Interfaces**:
- Input: [What it receives]
- Output: [What it produces]

**Key Design Decisions**:
- [Decision]: [Rationale]

### [Component 2 Name]
...

## Data Flow
[Sequence or flow diagram]

```
Input → [Process 1] → [Process 2] → Output
           ↓
        [Store]
```

## Interfaces

### External APIs
| Endpoint | Method | Purpose |
|----------|--------|---------|
| /api/v1/... | POST | ... |

### Data Formats
```json
{
  "field1": "description",
  "field2": 0
}
```

## Deployment
[How the system is deployed]

## Configuration
| Parameter | Default | Description |
|-----------|---------|-------------|
| SETTING_1 | value | ... |

## Operational Considerations
- **Monitoring**: [What to monitor]
- **Failure modes**: [What can fail and recovery]
- **Scaling**: [How to scale]
```

### Template 3: Technical Specification

```markdown
# [Feature/Component] Specification

## Status
Draft | Review | Approved | Implemented

## Summary
[One paragraph describing what this specifies]

## Motivation
[Why this is needed, what problem it solves]

## Requirements

### Functional Requirements
- **FR-1**: [Requirement] - [Priority: Must/Should/Could]
- **FR-2**: [Requirement] - [Priority]

### Non-Functional Requirements
- **NFR-1**: [Performance/Security/etc. requirement]

## Design

### Approach
[High-level approach chosen]

### Alternatives Considered
| Alternative | Pros | Cons | Why not chosen |
|-------------|------|------|----------------|
| Alt 1 | ... | ... | ... |

### Detailed Design
[Technical details]

## Interface Changes
[API changes, breaking changes, migration needs]

## Testing Strategy
- Unit tests: [What to test]
- Integration tests: [What to test]
- Acceptance criteria: [How to verify]

## Rollout Plan
[How this will be deployed/released]

## Open Questions
- [ ] [Question 1]
- [ ] [Question 2]
```

## Writing Guidelines

### For Complex Methods

1. **Start with "why"**: Before diving into "how", explain the problem being solved
2. **Build up complexity**: Start simple, add layers
3. **Use consistent notation**: Define symbols once, use consistently
4. **Show intermediate results**: Don't just show final equations

### For Architecture Docs

1. **Context first**: Show where this fits in the larger system
2. **One diagram per concept**: Don't overload diagrams
3. **Document decisions**: Capture *why* not just *what*
4. **Keep current**: Outdated docs are worse than no docs

### For Specifications

1. **Be precise**: Avoid ambiguous language
2. **Use examples**: Clarify with concrete cases
3. **Define scope**: Explicitly state what's not covered
4. **Version control**: Track changes to requirements

## Diagram Types

| Type | Best For | Tool |
|------|----------|------|
| Box-and-arrow | System context, data flow | ASCII, Mermaid |
| Sequence | Time-ordered interactions | Mermaid, PlantUML |
| Class/Object | OO architecture | Mermaid, PlantUML |
| State machine | Lifecycle, protocols | Mermaid |
| Table | Comparisons, specs | Markdown |

### ASCII Diagram Example
```
┌─────────────┐     ┌─────────────┐
│   Input     │────▶│  Process    │
└─────────────┘     └──────┬──────┘
                          │
                    ┌─────▼─────┐
                    │  Output   │
                    └───────────┘
```

### Mermaid Example
```mermaid
graph TD
    A[Input] --> B[Process]
    B --> C[Output]
    B --> D[(Storage)]
```

## Quality Checklist

- [ ] Can someone unfamiliar with the system understand the overview?
- [ ] Are all acronyms defined on first use?
- [ ] Are diagrams readable without color (for accessibility)?
- [ ] Is there a clear path from high-level to detail?
- [ ] Are assumptions stated explicitly?
- [ ] Is the scope clearly defined?
- [ ] Are examples included for complex concepts?
