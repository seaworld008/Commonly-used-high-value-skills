# Edit-session test sheet

Use a disposable contact and two visibly different names. Record device,
OS, locale, appearance, content size and input method. Choose the rows
affected by the change. Preserve the user's real contacts.

| Start | Action | Check |
| --- | --- | --- |
| New draft | Focus the last field with large text | Both the field and its validation message remain reachable. |
| Dirty draft | Attempt a swipe dismissal | Verify the agreed save or discard policy, including cancellation. |
| Nested picker | Cancel and return | The parent retains its draft, with focus on the originating control. |
| Invalid form | Activate Save with VoiceOver | Capture the spoken error, order of navigation and first focus target. |
| Submission in progress | Activate Save again | One intended write occurs. Progress remains understandable. |
| Failed save | Restore connectivity and retry | The draft survives and only the final accepted change persists. |

For a device-only issue, record a short reproduction and the last passing
simulator step. Keep visual observations separate from audio observations.
