# Approval Graphs and SoD

Approvals in Argent can be modeled as a directed acyclic graph of gates and dependencies.

Each gate carries:

- a gate identifier,
- a required approver class,
- a risk classification,
- provenance metadata recorded at decision time.

Segregation of duties templates constrain who may request, approve, and execute high-risk actions within the same process instance.

The reference code currently enforces only the simplest invariant: requester and approver identities must differ.
