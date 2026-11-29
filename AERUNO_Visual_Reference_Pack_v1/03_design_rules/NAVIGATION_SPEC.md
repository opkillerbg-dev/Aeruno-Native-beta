# AERUNO — Canonical Navigation Specification

## Locked five destinations

1. **Today** — daily overview, today's planned workout, daily activity and active-session context.
2. **Plan** — training schedule, weekly rhythm, plan management and planned sessions.
3. **Train** — workout execution, exercise selection/library and training tools. Running is an activity/workout mode, not a permanent top-level tab by default.
4. **Progress** — history, analytics, trends, milestones and personal records.
5. **Me** — profile, preferences and settings.

## Why the generated references differ

The moodboard and some screen explorations were generated as visual studies and contain inconsistent navigation labels, including Today/Move/Progress/Profile, Home/Workout/Progress/Run/Profile and Home/Plan/Progress/Run/Profile. Some show only four items. These are not approved navigation decisions.

## Design treatment

Use a five-item floating bottom navigation based on the existing Round 2 visual direction: selective warm-white translucent surface, true backdrop blur where supported, thin subtle border, rounded outer silhouette and a forest-green active pill. Maintain readable icon/label mapping and comfortable touch targets. Do not silently change destination count or semantics when designing a screen.

## Label policy

Use the exact labels **Today, Plan, Train, Progress, Me**. Avoid Home, Workout, Move, Run and Profile as replacements for these top-level destinations. Those words can still appear as page content, activity types or section labels where appropriate.
