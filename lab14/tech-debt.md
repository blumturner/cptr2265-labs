# Technical Debt Register - Student Grade Tracker

## Debt Register

| ID | Technical Debt | Classification | Story Points | Priority | Business Impact |
|---|---|---|---:|---|---|
| TD-01 | File operations do not explicitly specify encoding. | Inadvertent | 1 | High | Could cause data compatibility issues across operating systems. |
| TD-02 | Test coverage is not complete. | Inadvertent | 3 | High | Untested code could contain defects that affect grade calculations. |
| TD-03 | Application functionality is concentrated in one Python file. | Deliberate | 5 | Medium | Makes future features and maintenance more difficult. |
| TD-04 | Functions are missing docstrings. | Inadvertent | 2 | Medium | Makes the code harder for other developers to understand. |
| TD-05 | Pylint is installed without a pinned version in CI. | Inadvertent | 1 | Medium | Future pylint updates could introduce unexpected pipeline failures. |
| TD-06 | Source file is missing a final newline. | Inadvertent | 1 | Low | Creates formatting inconsistencies and unnecessary lint findings. |

## Remediation Plan

High-priority items should be addressed first because they could affect application reliability and data handling. Medium-priority items should be addressed during future development sprints. Low-priority formatting issues can be resolved alongside regular maintenance.

Total estimated remediation effort: 13 story points.