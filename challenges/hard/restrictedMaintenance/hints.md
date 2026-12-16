# Restricted Maintenance - Hints

## Hint 1

The provided VM already contains the tools you need. Treat its loopback interface as the place to begin your investigation. Enumerate services rather than guessing file paths.

## Hint 2

Inspect the HTTP service carefully, including common discovery files and locations that may have been excluded from indexing. Historical maintenance artifacts can disclose more than intended.

## Hint 3

After obtaining a shell on the target, inspect what the current account is permitted to do with `sudo`. Pay particular attention to **sudoedit**, its version, and how editor-related environment variables affect the list of files being edited.
