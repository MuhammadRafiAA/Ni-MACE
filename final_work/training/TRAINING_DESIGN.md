# Training design gate

**Decision: BLOCKED.** The available data cannot form a defensible new validation split. Validation is one bulk group (`mp-23`, 7 near-zero-force structures); the only available slab group outside training is `mp-1014111`, but it is the historical test already used for model evaluation. Selecting hyperparameters/checkpoints using it would violate the test firewall.

No new MACE training was started. This is an evidence-based stop, not a failed training attempt. A future run requires additional verified slab groups, a frozen group-aware split, explicit seed/configuration, checkpoint policy, and slab force-based validation.
