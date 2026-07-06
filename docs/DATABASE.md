# CareerPilot AI — Database Documentation

We use **SQLite** configured via **SQLAlchemy ORM** for local development, rapid prototyping, and ensuring a zero-configuration installation for academic environments.

## Schema Design
The schema is highly relational, utilizing one-to-many relationships anchored by the `User` table to build a comprehensive Career Profile.

### `users`
- Primary Key: `id` (Integer)
- Fields: `email`, `hashed_password`, `created_at`
- Relationships: `profile` (One-to-One)

### `profiles`
- Primary Key: `id` (Integer)
- Foreign Key: `user_id` -> `users.id`
- Fields: `full_name`, `country`, `state`, `career_stage`, `career_dna_json`, `profile_completion_pct`
- Relationships: `skills`, `projects`, `certifications`, `academic_history`, `professional_history`, `career_goal` (One-to-Many / One-to-One)

### `skills`
- Foreign Key: `profile_id` -> `profiles.id`
- Fields: `name`, `category`, `proficiency`, `years_experience`

### `academic_history` & `professional_history`
Stores the timeline of a user's background. Professional history is used to dynamically adjust ML salary estimates.

### `career_goals`
- Foreign Key: `profile_id` -> `profiles.id`
- Fields: `dream_role`, `target_timeline_months`, `weekly_learning_hours`
- Description: Acts as the "Target" state against which the profile's "Current" state is diffed by the Intelligence Engines.
