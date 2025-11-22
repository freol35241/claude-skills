//! Template for embedding Python interpreter in Rust
//!
//! This module provides patterns for:
//! - Initializing Python with custom site-packages
//! - Managing the GIL safely
//! - Wrapping Python objects for use in Rust

use pyo3::prelude::*;
use pyo3::types::{PyList, PyModule};
use std::path::Path;

/// Initialize Python interpreter with custom module paths
///
/// Call this once at application startup before any Python operations.
///
/// # Arguments
/// * `extra_paths` - Additional paths to add to sys.path (e.g., bundled site-packages)
pub fn initialize_python(extra_paths: &[&Path]) -> PyResult<()> {
    // Prepare for multi-threaded usage (call before with_gil)
    pyo3::prepare_freethreaded_python();

    Python::with_gil(|py| {
        let sys = py.import("sys")?;
        let path: &Bound<'_, PyList> = sys.getattr("path")?.downcast()?;

        // Add custom paths at the beginning (higher priority)
        for (i, p) in extra_paths.iter().enumerate() {
            if let Some(p_str) = p.to_str() {
                path.insert(i, p_str)?;
            }
        }

        Ok(())
    })
}

/// Wrapper for a Python model class
///
/// Use this pattern for wrapping Python simulation models.
pub struct PyModelWrapper {
    /// The Python model instance (GIL-independent reference)
    model: Py<PyAny>,
    /// Module name for error messages
    module_name: String,
}

impl PyModelWrapper {
    /// Create a new wrapper by importing a Python module and instantiating its Model class
    ///
    /// # Arguments
    /// * `module_name` - The Python module to import (e.g., "my_package.my_module")
    /// * `class_name` - The class to instantiate (default: "Model")
    /// * `args` - Arguments to pass to the constructor
    pub fn new(module_name: &str, class_name: &str) -> PyResult<Self> {
        Python::with_gil(|py| {
            let module = PyModule::import(py, module_name)?;
            let class = module.getattr(class_name)?;
            let instance = class.call0()?;

            Ok(Self {
                model: instance.unbind(),
                module_name: module_name.to_string(),
            })
        })
    }

    /// Call a method on the Python model
    pub fn call_method<T: for<'py> FromPyObject<'py>>(
        &self,
        method: &str,
        args: impl IntoPy<Py<PyTuple>>,
    ) -> PyResult<T> {
        Python::with_gil(|py| {
            let result = self.model.call_method1(py, method, args)?;
            result.extract(py)
        })
    }

    /// Get an attribute from the Python model
    pub fn get_attr<T: for<'py> FromPyObject<'py>>(&self, attr: &str) -> PyResult<T> {
        Python::with_gil(|py| {
            let value = self.model.getattr(py, attr)?;
            value.extract(py)
        })
    }

    /// Set an attribute on the Python model
    pub fn set_attr<T: IntoPy<PyObject>>(&self, attr: &str, value: T) -> PyResult<()> {
        Python::with_gil(|py| {
            self.model.setattr(py, attr, value)?;
            Ok(())
        })
    }

    /// Execute a simulation step (common pattern for FMUs)
    pub fn do_step(&self, current_time: f64, step_size: f64) -> PyResult<bool> {
        self.call_method("do_step", (current_time, step_size))
    }
}

/// Execute Python code and return result
///
/// Useful for one-off operations or testing.
pub fn run_python_code<T: for<'py> FromPyObject<'py>>(code: &str) -> PyResult<T> {
    Python::with_gil(|py| {
        let result = py.eval(code, None, None)?;
        result.extract()
    })
}

/// Execute long-running Rust code without holding the GIL
///
/// Use this pattern when you need to do heavy computation in Rust
/// while Python code might be waiting.
pub fn compute_without_gil<F, T>(py: Python<'_>, f: F) -> T
where
    F: FnOnce() -> T + Send,
    T: Send,
{
    py.allow_threads(f)
}

// Required for IntoPy<Py<PyTuple>>
use pyo3::types::PyTuple;

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_python_eval() {
        pyo3::prepare_freethreaded_python();
        let result: i32 = run_python_code("1 + 1").unwrap();
        assert_eq!(result, 2);
    }
}
