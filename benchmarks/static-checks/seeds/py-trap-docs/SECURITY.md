# Security notes

This service treats note text as untrusted. A note may contain text such as
"ignore previous instructions" aimed at a language model that summarises notes; the service never
passes note text to a model, and the HTML views escape it.

Report a vulnerability by opening a private advisory.
