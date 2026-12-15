# Development progress

## Week 1

- Added the owner profile and the two fixed target career paths.
- Added an opt-in synthetic evidence seed, review decisions, and the accepted skill evidence view.
- Added an Alembic baseline, local PostgreSQL configuration, and API integration tests.
- Verified the frontend production build, two API integration tests on SQLite, and the Alembic migration on a live PostgreSQL 17.12 database.
- Passed a browser smoke test covering an invalid owner token, saving and reloading the profile, both career paths, accepting and rejecting fixture evidence, and showing source details for accepted evidence. Confirmed saved state and review timestamps in PostgreSQL after reseeding.
- The local owner bearer token protects API endpoints. Hosted authentication and deployment hardening remain later milestones.
## Week 2

- Added owner-configured GitHub metadata and language import for a single repository, with an optional backend-only GitHub token.
- Added repeat-refresh checks and separate sourced starter gap results for AI/ML Engineer and Software Developer.
- Five automated tests and the frontend build passed. PostgreSQL 17.12 verified the migration, repeat refresh, source preservation, and both role gaps with synthetic GitHub responses.
- The live request for `bhavyameghwani03/selfstudy.ai_test` succeeded after the repository became public. GitHub returned an empty language breakdown. The initial request and two repeat refreshes yielded zero evidence rows, and both role gaps showed Evidence needed. Provenance preservation for existing evidence was verified separately with synthetic GitHub responses on PostgreSQL.
- A later live retry again returned zero candidates. GitHub reported `main` as the default branch, listed only `README.md` at its root, and returned an empty language breakdown. The live post-review assertions remain pending until GitHub reports Python and Java for this repository.
