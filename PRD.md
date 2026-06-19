# FocusFlow Test App - PRD

## Purpose
This is a minimal test application used to validate the leaderboard submission
and AI review pipeline. It is not a real product — it exists to confirm that
a public GitHub repository with a PRD.md at the root, a specific commit hash,
and a publicly accessible Azure deployment can be submitted and reviewed
end-to-end.

## Functional Requirements
- The app exposes a single HTTP endpoint at `/` that returns a 200 OK response
  with a short HTML page confirming the service is running.
- The app exposes a `/health` endpoint returning `{"status": "ok"}` for
  automated health checks.

## Non-Goals
- No authentication, persistence, or business logic. This app intentionally
  does nothing beyond responding to HTTP requests so the review pipeline can
  be exercised safely.
