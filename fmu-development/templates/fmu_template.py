"""
FMI3 Functional Mock-up Unit Template for PythonFMU3

This template provides a starting point for creating FMI3-compliant
co-simulation FMUs using PythonFMU3.

Usage:
    1. Copy this template to your project
    2. Rename the class and update metadata
    3. Add your variables in __init__
    4. Implement your model logic in do_step
    5. Build with: pythonfmu3 build -f your_model.py
"""

from pythonfmu3 import Fmi3Causality, Fmi3Variability, Fmi3Slave, Real, Integer, Boolean, String


class MyModel(Fmi3Slave):
    """
    Brief description of what this FMU models.

    Inputs:
        - input_var: Description [unit]

    Outputs:
        - output_var: Description [unit]

    Parameters:
        - param: Description [unit], default=X
    """

    author = "Your Name"
    description = "A brief description of this FMU"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # === Internal State ===
        self._state = 0.0

        # === Parameters (tunable before simulation) ===
        self.param = 1.0
        self.register_variable(
            Real("param", causality=Fmi3Causality.parameter,
                 variability=Fmi3Variability.tunable,
                 description="Example parameter",
                 start=1.0)
        )

        # === Inputs (continuous or discrete) ===
        self.input_var = 0.0
        self.register_variable(
            Real("input_var", causality=Fmi3Causality.input,
                 variability=Fmi3Variability.continuous,
                 description="Example input variable",
                 start=0.0)
        )

        # === Outputs ===
        self.output_var = 0.0
        self.register_variable(
            Real("output_var", causality=Fmi3Causality.output,
                 variability=Fmi3Variability.continuous,
                 description="Example output variable",
                 start=0.0)
        )

        # === Local variables (for debugging/logging) ===
        self.internal_state = 0.0
        self.register_variable(
            Real("internal_state", causality=Fmi3Causality.local,
                 variability=Fmi3Variability.continuous,
                 description="Internal state for debugging")
        )

    def setup_experiment(self, start_time: float, stop_time: float = None,
                         tolerance: float = None):
        """Called before initialization to set up time bounds and tolerance."""
        self._start_time = start_time
        self._stop_time = stop_time
        self._tolerance = tolerance

    def enter_initialization_mode(self):
        """
        Called when entering initialization mode.
        Parameters are set, inputs may be set.
        Use this to compute initial values for outputs.
        """
        # Compute initial outputs based on parameters and inputs
        self._update_outputs()

    def exit_initialization_mode(self):
        """Called when exiting initialization mode, before simulation starts."""
        pass

    def do_step(self, current_time: float, step_size: float) -> bool:
        """
        Perform one co-simulation step.

        Args:
            current_time: Current simulation time
            step_size: Requested step size (communication interval)

        Returns:
            True if step succeeded, False otherwise
        """
        # === Your model logic here ===

        # Example: simple integration
        # self._state += self.input_var * step_size

        # Example: algebraic relationship
        self.output_var = self.input_var * self.param

        # Update internal state for logging
        self.internal_state = self._state

        return True  # Step succeeded

    def _update_outputs(self):
        """Helper to update outputs based on current state."""
        self.output_var = self.input_var * self.param

    def terminate(self):
        """Called at the end of simulation for cleanup."""
        pass


# === Terminal Group Configuration (for SSP) ===
# If using terminal groups, define them in modelDescription.xml:
#
# <Terminals>
#   <Terminal name="mechanical_port" matchingRule="equality">
#     <TerminalMemberVariable valueReference="..."/>
#   </Terminal>
# </Terminals>
