# Quality Service Level Objectives (SLOs)

## Project: Student Grade Tracker

### 1. Availability SLO

- **Objective:** 99.5% of application startup attempts should succeed.
- **Measurement:** Track successful and failed startup attempts over a 30-day period.
- **Alert threshold:** Availability falls below 99.5%.

### 2. Performance SLO

- **Objective:** 95% of application operations should complete within 200 milliseconds, excluding time spent entering user input.
- **Measurement:** Measure operation execution times and calculate the 95th percentile.
- **Alert threshold:** The 95th percentile exceeds 200 milliseconds over a 24-hour period.

### 3. Error Rate SLO

- **Objective:** Fewer than 1% of operations should result in unexpected application errors.
- **Measurement:** Divide the number of operations resulting in a status code of 500 by the total number of attempted operations. Invalid user input is excluded from the error count.
- **Alert threshold:** The error rate reaches or exceeds 1% over a 24-hour period.

## Monitoring

Structured logs provide information about application startup, command execution, response codes, latency, and exceptions. These logs can be used to identify reliability and performance issues.

Since the Grade Tracker is a CLI application, availability is measured through successful startup attempts rather than continuous server uptime. Additional instrumentation would be needed to measure processing time separately from user input and reliably record failed startup attempts. Automated alerting is not currently implemented.