# Personal Claude Skills

Custom Claude Code skills tailored for simulation engineering, smart home automation, and data-driven performance modeling workflows.

## Skills Overview

| Skill | Purpose | Key Features |
|-------|---------|--------------|
| [fmu-development](#fmu-development) | FMI3 model development | PythonFMU3 templates, validation checklists, terminal groups |
| [esphome-device](#esphome-device) | IoT device configuration | Sonoff templates, Tasmota migration, MQTT setup |
| [python-rust-interop](#python-rust-interop) | Cross-language development | PyO3 patterns, embedded Python, stable ABI |
| [gam-modeling](#gam-modeling) | Performance analysis | PyGAM workflows, polar diagrams, diagnostics |
| [technical-docs](#technical-docs) | Documentation structure | Method templates, architecture docs, specs |

## Installation

These skills are designed for use with Claude Code. Place this directory where Claude can access it, or reference skills directly in conversations.

## Skill Details

### fmu-development

**Path**: `fmu-development/`

For developing FMI3-compliant Functional Mock-up Units using PythonFMU3.

**Use when:**
- Creating a new FMU
- Debugging variable causality/variability issues
- Setting up terminal groups for SSP composition
- Validating modelDescription.xml

**Includes:**
- `templates/fmu_template.py` - Complete PythonFMU3 class template
- Causality/variability compatibility matrix
- Common issues and solutions

---

### esphome-device

**Path**: `esphome-device/`

For configuring Sonoff and other ESP8266/ESP32 devices with ESPHome.

**Use when:**
- Setting up new Sonoff devices
- Migrating from Tasmota to ESPHome
- Configuring MQTT topics
- Troubleshooting connectivity

**Includes:**
- `templates/sonoff_basic.yaml` - Basic relay device
- `templates/sonoff_pow.yaml` - Power monitoring (POW R2)
- `templates/secrets.yaml.example` - Secrets template
- GPIO mappings for common Sonoff variants

---

### python-rust-interop

**Path**: `python-rust-interop/`

For bridging Python and Rust, particularly embedding Python in compiled applications.

**Use when:**
- Setting up PyO3/maturin projects
- Embedding Python runtime in Rust binaries
- Managing stable ABI concerns
- Bundling virtual environments in compiled artifacts

**Includes:**
- `templates/embedded_python_cargo.toml` - Cargo configuration
- `templates/embed_python.rs` - Python embedding patterns
- GIL management patterns
- Troubleshooting guide

---

### gam-modeling

**Path**: `gam-modeling/`

For building Generalized Additive Models with PyGAM, particularly for sailing/aerodynamic performance analysis.

**Use when:**
- Starting a new GAM analysis
- Selecting spline terms and constraints
- Generating polar diagrams
- Diagnosing model fit issues

**Includes:**
- `templates/gam_analysis.py` - Complete analysis workflow
- Term selection guide (s, l, f, te)
- Partial dependence plotting
- Physical constraint enforcement

---

### technical-docs

**Path**: `technical-docs/`

For creating structured documentation for complex technical methods and systems.

**Use when:**
- Documenting a new method or algorithm
- Writing architecture documentation
- Creating technical specifications
- Structuring scattered documentation

**Includes:**
- `templates/method_template.md` - Method documentation template
- Architecture documentation patterns
- Specification template
- Quality checklist

## Directory Structure

```
claude-skills/
├── README.md
├── fmu-development/
│   ├── SKILL.md
│   └── templates/
│       └── fmu_template.py
├── esphome-device/
│   ├── SKILL.md
│   └── templates/
│       ├── sonoff_basic.yaml
│       ├── sonoff_pow.yaml
│       └── secrets.yaml.example
├── python-rust-interop/
│   ├── SKILL.md
│   └── templates/
│       ├── embedded_python_cargo.toml
│       └── embed_python.rs
├── gam-modeling/
│   ├── SKILL.md
│   └── templates/
│       └── gam_analysis.py
└── technical-docs/
    ├── SKILL.md
    └── templates/
        └── method_template.md
```

## Adding New Skills

To add a new skill:

1. Create a directory: `mkdir my-new-skill/templates`
2. Create `SKILL.md` with YAML frontmatter:
   ```yaml
   ---
   name: My New Skill
   description: Brief description of what this skill does
   ---
   ```
3. Add templates and helpers in the `templates/` subdirectory
4. Update this README

## Future Skills (Candidates)

Based on workflow patterns, these additional skills could be valuable:

- **ssp-composition**: SSP standard system composition and terminal mapping
- **devcontainer-setup**: Reproducible development environment configuration
- **colregs-analysis**: Maritime collision risk assessment workflows
- **mqtt-architecture**: MQTT topic design and broker configuration
