---
name: FMU Development Assistant
description: Guides FMI3 Functional Mock-up Unit development with templates, validation, and best practices for Python-based FMUs using PythonFMU3.
---

# FMU Development Assistant

Use this skill when working on FMI3-compliant Functional Mock-up Units, particularly with PythonFMU3.

## When to Invoke

- Creating a new FMU from scratch
- Debugging FMU variable causality/variability issues
- Setting up terminal groups for interconnection
- Generating or validating modelDescription.xml
- Troubleshooting co-simulation stepping issues

## Workflow

### 1. New FMU Creation

When creating a new FMU, follow this structure:

```
my_fmu/
├── my_model.py          # Main FMU class
├── modelDescription.xml # Generated or manual
├── resources/           # Additional data files
└── binaries/            # Platform-specific builds
```

### 2. Variable Declaration Checklist

For each variable, verify:
- [ ] **Causality**: input, output, parameter, calculatedParameter, local
- [ ] **Variability**: constant, fixed, tunable, discrete, continuous
- [ ] **Valid combinations** (see matrix below)
- [ ] **Initial value** appropriate for variability
- [ ] **Units** specified for physical quantities

#### Causality/Variability Matrix (FMI3)

| Causality | constant | fixed | tunable | discrete | continuous |
|-----------|----------|-------|---------|----------|------------|
| parameter | ✓ | ✓ | ✓ | - | - |
| calculatedParameter | - | ✓ | ✓ | - | - |
| input | - | - | - | ✓ | ✓ |
| output | - | - | - | ✓ | ✓ |
| local | ✓ | ✓ | ✓ | ✓ | ✓ |
| independent | - | - | - | - | ✓ |

### 3. Terminal Groups for Interconnection

When setting up terminal groups (for SSP composition):

```xml
<Terminals>
  <Terminal name="force_output" matchingRule="equality">
    <TerminalMemberVariable valueReference="1"/>
  </Terminal>
</Terminals>
```

Key considerations:
- Terminal names must be unique within the FMU
- matchingRule: "equality" (exact match) or "assignmentByName"
- Group related variables for cleaner system composition

### 4. PythonFMU3 Class Template

Use the template at `templates/fmu_template.py` as a starting point.

Key methods to implement:
- `__init__`: Register variables with `self.register_variable()`
- `do_step`: Implement the model logic for co-simulation
- `setup_experiment`: Initialize with start time and tolerance
- `enter_initialization_mode` / `exit_initialization_mode`: Setup phase

### 5. Common Issues & Solutions

**Issue: Variable not updating during co-simulation**
- Check variability is `discrete` or `continuous`, not `fixed`
- Verify causality allows modification (input vs parameter)

**Issue: FMU fails validation**
- Run `fmpy validate model.fmu`
- Check modelDescription.xml against schema
- Verify all valueReferences are unique

**Issue: Step size causing instability**
- For stiff systems, reduce communication step size
- Consider adding internal substeps in `do_step`

### 6. Build & Validate

```bash
# Build FMU with PythonFMU3
pythonfmu3 build -f my_model.py

# Validate with FMPy
fmpy validate my_model.fmu

# Quick simulation test
fmpy simulate my_model.fmu --stop-time 10
```

## Related Standards

- FMI 3.0 Specification: https://fmi-standard.org/
- SSP 1.0 for system composition
- Consider using fmpy for validation and testing
