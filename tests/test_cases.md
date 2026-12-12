# Automated test cases

Run `python -m unittest discover -s tests -v` from the project root.

| Test | Expected result |
|---|---|
| Invalid input | Reject text and out-of-range integers |
| Win and feedback | Correct higher/lower feedback and attempt count |
| Loss | Stop at attempt limit and reveal target |
| Medium difficulty | Correct range and result |
| Empty history | Empty list and friendly message |
| CSV persistence | Records round-trip; single header |
| Statistics | Correct wins, losses, success rate and average |
| No wins | Best winning attempt count is N/A |
| Invalid history | Reject invalid attempts |
| Main menu | Play, save, display statistics and exit |

Manual check: run the interactive game twice to verify history persists between sessions. Automated tests use temporary files.
