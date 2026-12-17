"""From-scratch 1D Partial Differential Equation solver (Heat/Diffusion Equation).

Used for modeling smooth harmonic field distributions and continuous visual curve
relaxation across geometric constructions.
"""

from math_engine.complex_math import validate_real
from math_engine.exceptions import InvalidInputError


class HeatEquation1DSolver:
    """Explicit Finite-Difference solver for u_t = alpha * u_xx on [0, L]."""

    def __init__(self, alpha: float, length: float, num_points: int) -> None:
        self.alpha = validate_real(alpha, "alpha")
        self.length = validate_real(length, "length")
        if self.alpha <= 0 or self.length <= 0:
            raise InvalidInputError("Diffusivity alpha and length must be positive.")
        if isinstance(num_points, bool) or not isinstance(num_points, int) or num_points < 3:
            raise InvalidInputError("num_points must be an integer >= 3.")
        self.num_points = num_points
        self.dx = self.length / (self.num_points - 1)

    def step(self, state: list[float], dt: float) -> list[float]:
        """Advance PDE state by one explicit time step dt subject to CFL stability."""
        time_step = validate_real(dt, "dt")
        if time_step <= 0:
            raise InvalidInputError("Time step dt must be positive.")
        if not isinstance(state, list) or len(state) != self.num_points:
            raise InvalidInputError(f"State must be a list of length {self.num_points}.")
        validated_state = [validate_real(v, f"state[{idx}]") for idx, v in enumerate(state)]

        r = self.alpha * time_step / (self.dx**2)
        if r > 0.5:
            raise InvalidInputError(f"Unstable CFL condition: r={r:.4f} > 0.5. Reduce dt.")

        next_state = list(validated_state)
        for i in range(1, self.num_points - 1):
            next_state[i] = validated_state[i] + r * (
                validated_state[i + 1] - 2.0 * validated_state[i] + validated_state[i - 1]
            )
        return next_state