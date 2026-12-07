"""Strategic Engineering Intelligence: Strategos, Lencioni, Lumen, Looking-Glass."""

from .engine import (
    allocate_force_concentration,
    audit_conway_isomorphism,
    score_lencioni_health,
    solve_looking_glass,
)
from .license_guard import LicenseStatus, check_license
from .models import (
    ForceAllocationReport,
    LencioniMetrics,
    LencioniReport,
    LookingGlassReport,
    LumenReport,
    TerrainObjective,
)

__all__ = [
    "ForceAllocationReport",
    "LencioniMetrics",
    "LencioniReport",
    "LicenseStatus",
    "LookingGlassReport",
    "LumenReport",
    "TerrainObjective",
    "allocate_force_concentration",
    "audit_conway_isomorphism",
    "check_license",
    "score_lencioni_health",
    "solve_looking_glass",
]

__version__ = "0.1.0"
