# Patch content: new section for `docs/tasks_guide.md`

> **Status**: local draft, **not submitted**. Intended as a **documentation PR**
> (not a new task PR) to `google-research/android_world`, after an issue has
> confirmed scope. See `SUBMIT.md`.
>
> The text below is written to match the style of the existing guide (four
> numbered steps, `adb` commands, class/method signatures, manual validation
> requirements). It adds **one validation section only**; it does not add a task,
> does not change `is_successful`, and does not modify any evaluator.

---

## 5. Validating tasks with accessibility forwarding and non-visual channels

AndroidWorld starts its emulator with `-grpc 8554`, which the README describes as
needed for communication with the **accessibility forwarding app**. `AndroidEnv`
exposes `UI elements` alongside screenshots, and the MiniWoB++ suite renders
common input elements as native Android UI widgets rather than HTML. Together
these make it possible to check that a task's validation logic does not
implicitly depend on a visual-only channel.

> **Scope note.** This section is about **how to validate a task**, not about
> changing how success is measured. The existing `is_successful` implementations
> (SQLite row integrity via `validate_rows_addition_integrity`, or file creation
> via `file_validators.CreateFile`) remain authoritative. AndroidWorld does not
> evaluate whether an agent's status messages, confirmations, or fallback
> channels are accessible; an accessible interaction benchmark is a separate
> concern.

### 5.1 Confirm the accessibility forwarding connection

Start the emulator with the gRPC port, then check that the forwarding app is
reachable and that UI elements are populated:

```bash
emulator -avd AndroidWorldAvd -grpc 8554
adb shell ls data/data/<package_name>/
```

In a task runner or a short Python snippet, inspect the same `env` object your
task receives:

```python
state = env.get_state()          # or the equivalent AsyncEnv accessor
ui_elements = state.ui_elements  # populated by accessibility forwarding
assert ui_elements, "accessibility forwarding returned no UI elements"
```

If `ui_elements` is empty, the gRPC port or the forwarding app is not set up
correctly; do not proceed with the non-visual checks below.

### 5.2 Check that task templates are readable without screenshots

For a task class, verify that the `template` and every field used by
`generate_random_params()` can be consumed from `ui_elements` (content
descriptions, text, and widget roles), not only from pixel content:

```python
class MyTask(task_eval.TaskEval):
    complexity = 2
    schema = file_validators.CreateFile.schema
    template = "Create a note named {file_name} with the following text: {text}"

    @classmethod
    def generate_random_params(cls) -> dict[str, str | int]:
        return {"file_name": "...", "text": "..."}

    def is_successful(self, env: interface.AsyncEnv) -> float:
        return self.create_file_task.is_successful(env)
```

A quick manual check: hide or ignore the screenshot in your agent loop and
confirm that the relevant widget text still appears in `ui_elements`. Record
which widgets carry text / content-description and which do not. Widgets without
either are a **validation gap in the fixture**, not an agent failure.

### 5.3 Verify state changes are observable

When `initialize_task`, an agent step, or `tear_down` changes app state, confirm
that the change is reflected in `ui_elements` (for example a progress or status
widget), or explicitly record that it is not observable through the
accessibility tree:

```python
def initialize_task(self, env: interface.AsyncEnv) -> None:
    super().initialize_task(env)
    self.create_file_task.initialize_task(env)
    # inspect env.get_state().ui_elements here
```

> AndroidWorld will automatically clear the database and all app state when
> `initialize_state` and/or `tear_down` are called, as described in the existing
> guide. Do not add teardown logic solely for this validation step.

### 5.4 Manual validation checklist

As with every new task in this guide, **manually test the validation logic**.
For the non-visual channel checks, record:

- [ ] `-grpc 8554` is used and `ui_elements` is non-empty.
- [ ] All `template` parameters are reachable as text / content-description.
- [ ] The `is_successful` evaluator depends only on app data state (SQLite rows
      or files), not on screenshot content or visual styling.
- [ ] Widgets lacking text / content-description are documented as fixture
      gaps, not counted as agent failures.
- [ ] `python minimal_task_runner.py --task=<TaskClass>` and
      `python run.py --suite_family=android_world --tasks=<TaskClass>` were run
      and their outputs recorded.

### 5.5 What this section deliberately does not cover

This section does **not** define accessibility success criteria, assistive
technology behaviours, or an accessibility benchmark. It only documents how a
task author can verify that AndroidWorld's accessibility forwarding interface
is healthy and that a task's validator is not accidentally visual-only. Any
proposal to change success criteria belongs in a separate issue so that the
benchmark's `durable reward signals` remain comparable across runs.
