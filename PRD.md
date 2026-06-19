# Saju & Zodiac Fortune Web App - PRD

## Purpose
A simple web app where a user enters their birth date (and optionally birth
hour) and receives:
1. Their Korean four-pillar saju (사주팔자) — year, month, day, and (if hour
   given) hour pillars, each expressed as a heavenly stem + earthly branch,
   plus a five-element (오행) distribution summary.
2. Their Western zodiac sign and a short personality blurb.

## Functional Requirements
- `GET /` shows a form for birth date (required) and birth hour 0-23
  (optional).
- `POST /` calculates and displays:
  - Year/month/day/hour pillars (stem + branch) using the standard
    solar-term-based saju method, with the day pillar computed exactly from
    a 60-day cycle anchored at a known 갑자(jiazi) reference date.
  - A five-element count derived from the stems.
  - The Western zodiac sign for the birth date and a short blurb.
- `GET /health` returns `{"status": "ok"}` for automated health checks.

## Known Limitations
- Year/month pillar boundaries use fixed average solar-term dates (e.g.
  입춘 ≈ Feb 4) rather than exact yearly astronomical solar-term times, which
  can shift by a day in rare cases near a boundary.

## Non-Goals
- No user accounts, persistence, or paid features. No timezone/location
  handling beyond the entered local birth date and hour.
