# Quality Gates

## Branch Protection Rules

The main branch of the Student Grade Tracker repository is protected by the following rules:

### Required Approving Review

At least one approving review is required before a pull request can be merged. This helps catch bugs, maintainability issues, and other problems before changes reach the main branch.

### Required CI Checks

All required CI checks must pass before merging. These include the build, unit tests, integration tests, and static analysis. This prevents changes that fail automated quality checks from being merged.

### Up-to-Date Branch

The feature branch must be up to date with the main branch before merging. This ensures that changes are tested against the latest version of the project and reduces the risk of integration problems.

## Impact on Workflow

These rules help maintain a stable main branch by requiring both automated testing and human review. Instead of relying on developers to manually verify every change, GitHub enforces these requirements before merging.
