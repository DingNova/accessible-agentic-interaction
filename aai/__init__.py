"""Accessible Agentic Interaction (AAI).

A zero-dependency reference implementation of two citable artefacts:

* **AAI-Bench** - an open benchmark for accessible agentic interaction.
* **AAI-Check** - an accessibility compliance checker for agent surfaces.

The package is intentionally stdlib-only: an individual contributor can
reproduce every reported number offline, without an API key, a GPU, or a
package index. See ``docs/01-STANDARDS-MAPPING.md`` for the clause mapping
to ISO/IEC PWI 27081 (JTC 1/SC 35), WCAG 2.2 and the domestic accessibility gap in GB/Z 242-2026.
"""

__version__ = "0.1.0"
__schema_version__ = "0.1.0"

__all__ = [
    "schema",
    "rubric",
    "runner",
    "checker",
    "report",
    "cli",
]
