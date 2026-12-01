# Risk Register – Student Grade Tracker

## Project Overview

The Student Grade Tracker is a Python command-line application that allows users to manage courses, assignments, and grades.

## Identified Risks

| ID | Risk | Probability | Impact | Mitigation Strategy |
|---|---|---|---|---|
| R1 | User data is lost or corrupted | Medium | High | Validate saved data and maintain a backup. |
| R2 | Incorrect course average calculations | Medium | High | Test calculations using different grades and edge cases. |
| R3 | Invalid user input causes crashes | High | Medium | Add input validation and exception handling. |
| R4 | CI/CD pipeline fails | Medium | High | Test changes locally and review GitHub Actions logs. |
| R5 | Docker deployment fails | Medium | High | Build and test the Docker image before release. |
| R6 | Project misses the release deadline | Medium | High | Prioritize essential features and track milestone progress. |
| R7 | Code changes break existing features | Medium | High | Run automated regression tests before merging changes. |
| R8 | Git merge conflicts delay development | Low | Medium | Keep branches updated and make smaller commits. |

## Risk Monitoring

Risks will be reviewed throughout development. Risks with a High probability or impact will receive priority, and mitigation strategies will be updated as needed.