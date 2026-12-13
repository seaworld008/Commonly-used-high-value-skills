# Picker contract tests

Record observable behavior at the public boundary. A test can use the
project's current component harness and assert through roles and labels.

| Initial render | Action | Observable result |
| --- | --- | --- |
| Controlled value A | Pick B, parent defers the update | One change event for B. The displayed value remains A. |
| Same picker | Parent accepts B | Display B without a second change event. |
| Controlled value B | Parent sends a supported empty value | No selection. Do not fall back to an old default. |
| Uncontrolled picker with default A | Pick B and rerender a sibling | Selection remains B. |
| Two editors in different roots | Close one dialog | Focus returns to its opener. Selection in the other root survives. |

A useful compatibility test runs a single interaction trace against both
interfaces. For example, record the events for opening the dialog, pressing
Escape, reopening, selecting a result and submitting. Compare the sequence
of event names and values as well as the final DOM. If the old API allowed
an impossible state, decide how the wrapper handles it before removing it.
