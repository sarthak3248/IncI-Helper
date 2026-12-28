# Database Connection Pool Exhaustion

## Symptoms

- Database connection acquisition timeouts.
- Increased HTTP 500 error rates.
- High request latency.
- Connection pool utilization near 100%.

## Possible causes

- Insufficient connection pool size.
- Database connection leaks.
- Long-running database transactions.
- Increased application traffic.

## Investigation steps

1. Inspect database connection pool utilization.
2. Review recent deployment configuration changes.
3. Check active database connections.
4. Correlate database timeout errors with application failures.

## Recommended remediation

- Review recent connection pool configuration changes.
- Investigate unreleased database connections.
- Consider restoring a previously validated configuration.
- Obtain human approval before applying changes.