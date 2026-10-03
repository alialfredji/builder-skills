# Focused security check
For the changed boundary, check authorization and ownership, input/output validation, secret handling, and failure behavior. Parameterize database queries and encode rendered untrusted content. Verify object-level access, not just whether someone is signed in. Avoid exposing cookies, credentials, signed URLs, or private content in logs and artifacts.

Trust follows who authored data: browser text, logs, upstream JSON, filenames, and model output can all be untrusted. For destructive operations, independently verify the exact target and ownership; path shape alone is not authorization. For derived file targets, use a bounded root and resolve symlinks before mutation. Keep review tied to realistic exploit paths; report assumptions and missing evidence.
