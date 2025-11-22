---
name: Python-Rust Interoperability
description: Guides embedding Python in Rust applications using PyO3, stable ABI considerations, and patterns for FMU development with embedded Python runtimes.
---

# Python-Rust Interoperability

Use this skill when bridging Python and Rust, particularly for embedding Python interpreters in compiled applications.

## When to Invoke

- Setting up a new PyO3/maturin project
- Embedding Python runtime in Rust (for FMUs or other compiled artifacts)
- Debugging Python-Rust interop issues
- Managing Python virtual environments in embedded contexts
- Addressing stable ABI concerns

## Core Challenges

1. **ABI Stability**: Python's C API changes between versions
2. **GIL Management**: Global Interpreter Lock handling in multi-threaded contexts
3. **Virtual Environments**: Bundling dependencies with compiled artifacts
4. **Memory Safety**: Bridging Rust's ownership with Python's GC

## Approaches

### Approach 1: PyO3 (Recommended for most cases)

Best for:
- Rust libraries callable from Python
- Embedding Python in Rust applications
- Active maintenance and good documentation

```toml
# Cargo.toml
[dependencies]
pyo3 = { version = "0.21", features = ["auto-initialize"] }
```

### Approach 2: rust-cpython

Best for:
- Legacy projects
- Simpler API for basic use cases

### Approach 3: FFI with libpython

Best for:
- Maximum control
- Specific ABI version requirements
- Custom embedding scenarios

## Workflow

### 1. Project Setup (PyO3 + Maturin)

```bash
# Create new project
mkdir my_rust_python && cd my_rust_python
maturin init --bindings pyo3

# Or for embedding Python in Rust binary
cargo new my_embedded_python
```

For embedding Python (not just bindings):

```toml
# Cargo.toml
[dependencies]
pyo3 = { version = "0.21", features = ["auto-initialize", "extension-module"] }
```

### 2. Stable ABI Considerations

**The Problem**: Python's C API is not stable across minor versions. An extension built for Python 3.10 may not work with 3.11.

**Solutions**:

#### Option A: Limited API (abi3)
```toml
# Cargo.toml
[dependencies]
pyo3 = { version = "0.21", features = ["abi3-py38"] }
```

Tradeoffs:
- ✅ Single binary works across Python 3.8+
- ❌ Limited API surface (some features unavailable)
- ❌ Potential performance overhead

#### Option B: Version-specific builds
Build separate wheels for each Python version:
```toml
# pyproject.toml
[tool.maturin]
python-source = "python"
```

### 3. Embedding Python Runtime

For FMUs or standalone applications that need Python:

```rust
use pyo3::prelude::*;
use pyo3::types::PyModule;

fn main() -> PyResult<()> {
    // Initialize Python interpreter
    pyo3::prepare_freethreaded_python();

    Python::with_gil(|py| {
        // Add custom module search path (for bundled venv)
        let sys = py.import("sys")?;
        let path: &PyList = sys.getattr("path")?.downcast()?;
        path.insert(0, "/path/to/bundled/site-packages")?;

        // Import and use Python code
        let my_module = PyModule::import(py, "my_python_module")?;
        let result = my_module.call_method1("process", (42,))?;

        Ok(())
    })
}
```

### 4. Bundling Virtual Environment

For distributing Python dependencies with your Rust binary:

#### Structure:
```
my_fmu/
├── my_binary (Rust executable)
└── python_env/
    ├── lib/
    │   └── python3.x/
    │       └── site-packages/
    │           ├── numpy/
    │           └── your_deps/
    └── pyvenv.cfg
```

#### Using include_dir for embedding:
```rust
use include_dir::{include_dir, Dir};

static PYTHON_PACKAGES: Dir = include_dir!("$CARGO_MANIFEST_DIR/python_env/site-packages");

fn setup_embedded_python() -> PyResult<()> {
    // Extract to temp directory at runtime
    let temp_dir = tempfile::tempdir()?;
    PYTHON_PACKAGES.extract(&temp_dir)?;

    Python::with_gil(|py| {
        let sys = py.import("sys")?;
        let path = sys.getattr("path")?;
        path.call_method1("insert", (0, temp_dir.path().to_str().unwrap()))?;
        Ok(())
    })
}
```

### 5. GIL Management

```rust
// Release GIL for long-running Rust operations
Python::with_gil(|py| {
    let result = py.allow_threads(|| {
        // This code runs without holding the GIL
        expensive_rust_computation()
    });
});

// Acquire GIL from Rust thread
fn callback_from_rust() {
    Python::with_gil(|py| {
        // Safe to call Python here
    });
}
```

### 6. Common Patterns for FMU Development

#### Pattern: Python model with Rust wrapper
```rust
pub struct PyModelWrapper {
    model: Py<PyAny>,
}

impl PyModelWrapper {
    pub fn new(module_name: &str) -> PyResult<Self> {
        Python::with_gil(|py| {
            let module = PyModule::import(py, module_name)?;
            let model = module.getattr("Model")?.call0()?;
            Ok(Self { model: model.into() })
        })
    }

    pub fn step(&self, time: f64, dt: f64) -> PyResult<()> {
        Python::with_gil(|py| {
            self.model.call_method1(py, "step", (time, dt))?;
            Ok(())
        })
    }
}
```

### 7. Troubleshooting

**"Python interpreter not found"**
- Set `PYTHON_SYS_EXECUTABLE` environment variable
- Ensure Python is in PATH during build

**"Symbol not found" at runtime**
- ABI mismatch: rebuild with matching Python version
- Consider using abi3 feature

**GIL deadlocks**
- Never call Python from a thread that might already hold the GIL
- Use `py.allow_threads()` for long operations

**Import errors for bundled packages**
- Verify `sys.path` includes your site-packages
- Check for missing native dependencies (numpy, etc.)

## Related Resources

- PyO3 Guide: https://pyo3.rs/
- Maturin: https://github.com/PyO3/maturin
- rust-fmi for FMI bindings
