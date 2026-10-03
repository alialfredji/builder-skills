# Small production operations checklist
Use a health check and useful logs for failures in the core journey. A log should identify the operation, run/request, and entry point without leaking secrets. Add queue job/provider IDs when they help reconcile actions.

Confirm target environment, configuration, artifact version, and a workable rollback before an authorized deployment. Read back the deployed URL/API and changed behavior. Report successful deployment separately from visual/functional verification. Escalate from simple logs and health checks to metrics/tracing only when diagnosing or operating the service requires them.
