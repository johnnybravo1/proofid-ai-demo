# Security and governance

- The agent never calls tools directly. All tool traffic goes through the organisation's
  AI gateway, which authenticates the user (OIDC) and applies a per-tool policy.
- Tools that change data (`claims.pay`, `employees.export`) are denied to the agent.
- Every tool call is logged with the requesting user, the tool and the policy decision.
- Report a vulnerability by opening an issue labelled `security` (this is a demo repository;
  do not post real data).
