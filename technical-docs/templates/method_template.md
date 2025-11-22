# [Method Name]

> Brief one-line description of the method

## Overview

[2-3 sentences explaining:
- What problem does this method solve?
- What is the key insight or approach?
- When should this method be used?]

## Background

### Prerequisites

Before understanding this method, familiarity with these concepts is helpful:

- **[Concept 1]**: [Brief explanation or reference]
- **[Concept 2]**: [Brief explanation or reference]

### Context

[Where does this method fit in the broader landscape? What related approaches exist?]

## Method Description

### Core Principle

[Explain the fundamental idea in 1-2 paragraphs. Use an analogy if helpful.]

### Mathematical Formulation

[Present the key equations with clear explanations]

The method is defined by:

$$
y = f(x_1, x_2, \ldots)
$$

where:
- $y$ = [output description, units]
- $x_1$ = [input 1 description, units]
- $x_2$ = [input 2 description, units]

[Additional equations as needed, building up complexity]

### Algorithm

```
Input: [describe inputs]
Output: [describe outputs]

1. [Step 1 description]
   - [Sub-step if needed]

2. [Step 2 description]

3. [Step 3 description]

Return: [what is returned]
```

### Object-Oriented Structure

[If the method has a natural OO representation]

```
MainClass
├── Attributes
│   ├── attr1: Type  # [purpose]
│   └── attr2: Type  # [purpose]
│
└── Methods
    ├── __init__(params)    # Initialize with [what]
    ├── compute()           # Main computation
    └── validate()          # Verify [what]

HelperClass
├── ...
```

## Implementation

### Input Specification

| Parameter | Type | Units | Range | Description |
|-----------|------|-------|-------|-------------|
| param1 | float | m/s | > 0 | [Description] |
| param2 | array | - | - | [Description] |

### Output Specification

| Output | Type | Units | Description |
|--------|------|-------|-------------|
| result | float | N | [Description] |

### Example

```python
# Example implementation/usage

# Setup
param1 = 10.0  # [units]
param2 = [1.0, 2.0, 3.0]

# Create instance
model = MethodClass(param1, param2)

# Run computation
result = model.compute()

# Expected output: approximately [value]
print(f"Result: {result:.3f}")
```

## Validation

### Test Cases

| Test Case | Input | Expected Output | Notes |
|-----------|-------|-----------------|-------|
| Baseline | [values] | [value] | [why this tests the method] |
| Edge case | [values] | [value] | [what edge case] |

### Verification Approach

[How to verify the implementation is correct. Reference papers, benchmarks, etc.]

## Limitations and Assumptions

### Assumptions

1. **[Assumption 1]**: [What is assumed and when it might not hold]
2. **[Assumption 2]**: [What is assumed and when it might not hold]

### Limitations

1. **[Limitation 1]**: [What the method cannot do, potential workarounds]
2. **[Limitation 2]**: [Performance limits, accuracy bounds, etc.]

### Known Issues

- [Issue 1]: [Description and status]

## Extensions

[Optional: How the method could be extended or variations that exist]

## References

1. [Author, "Title", Publication, Year] - [What this reference provides]
2. [Author, "Title", Publication, Year] - [What this reference provides]

---

*Document version: 1.0*
*Last updated: YYYY-MM-DD*
