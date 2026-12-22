# Factory spec notes

By Aventure Cloud

A factory spec is a contract: inputs, stages, gates, roles, repositories,
outputs, and evidence. If a rule is not written in the spec, an agent should
not invent it at run time. High-risk stages (merge, deploy, data change)
need a human gate. Every stage should emit evidence: what ran, what changed,
which tests passed, and who approved.
