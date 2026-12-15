+++
id = "concord-obligation-bands"
title = "Concord research on proportional-rigor obligation bands"
source = "https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md"
kind = "research report"
date = "2026-08-06"
topics = ["decision-governance", "verification", "security-and-trust"]
related = ["anthropic-building-effective-agents"]
+++

# Concord research on proportional-rigor obligation bands

## Scope and currency

The report records acceptance on 2026-08-06; a separate publication date is unknown. Last checked: 2026-12-15. The operator accepted the bands in [CD-0006 R2](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/decisions/CD-0006-concord-root-product-policy.md#L150-L163). Acceptance is not evidence that the bands were implemented or effective. Later decisions, real applications and revised standards may change the assessment. Topics: [Decision governance](../../TOPICS.md#decision-governance), [Verification](../../TOPICS.md#verification), [Security and trust](../../TOPICS.md#security-and-trust).

## Evidence

### The report combines a floor with independent maturity and audience obligations

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md#L15-L25) proposes a global floor plus the greater applicable obligation per dimension from independent maturity and declared audience bands; additional policy may strengthen but not weaken the floor. Its [floor](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md#L32-L38) includes purpose and owner, a proof artifact and no silent weakening. The [bands](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md#L40-L62) range from prototype to production and deprecation, and operator-only to public commitment. The report rates the [prototype, alpha, operator_only and limited bands](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md#L58-L62) medium-high confidence, as judgment calls to review after first real application.

[NIST FIPS 199](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf#page=8), printed page 4, takes the highest impact per confidentiality, integrity and availability objective across resident information types. That is an analogy for a maximum, not validation of Concord's different axes, proof-artifact floor or formula. The standard categorizes federal information systems; it does not establish the effectiveness of Concord's obligations. The report is a secondary design synthesis, not a comparative trial; operational cost, accepted results and independent reproduction are unknown.

### Release and security examples support different parts of the proposal

[SemVer 2.0.0](https://semver.org/spec/v2.0.0.html) says a 0.y.z API should not be considered stable, and distinguishes compatible from incompatible API changes; it does not require Concord's prototype proof artifact. [Microsoft's SDL-LOB guidance](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/dd831971(v=msdn.10)) describes asset-centric threat modeling for line-of-business applications and calls for threat models at all risk levels. [Google's SRE account](https://sre.google/sre-book/evolving-sre-engagement-model/) describes a production readiness review as a prerequisite for SRE assuming production responsibility, not a universal launch requirement. These are standards and vendor accounts for different settings, not a controlled evaluation of the proposed bands. Artifact functionality and independent reproduction are unknown.

This proposal **extends** [Anthropic's advice on testing and stopping conditions](../anthropic-building-effective-agents.md#anthropic-describes-feedback-and-stopping-conditions-for-open-ended-agents) from agent execution to declared release and audience obligations; the sources do not test the combined scheme.

### The risk-matrix critique does not prove the proposed formula

The [report](https://github.com/Sharper-Flow/concord/blob/b495a3b39fdb54358fe1a9d0dfd25bf75d7f47db/.concord/docs/research/R2-obligation-bands.md#L27-L30) attributes poor resolution and range compression to Cox's 2008 risk-matrix critique and argues against a 5×3 matrix. The [publisher page](https://onlinelibrary.wiley.com/doi/10.1111/j.1539-6924.2008.01030.x) returned HTTP 403; the paper was not independently read. Risk matrices and Concord's maturity-by-audience obligation mapping are different constructions, so the report's extrapolation and high-confidence claim remain unverified. Independent reproduction and practical calibration are unknown.
