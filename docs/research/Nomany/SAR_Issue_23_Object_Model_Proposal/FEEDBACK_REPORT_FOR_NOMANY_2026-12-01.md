# Feedback Report: SAR Issue 23 Object Abstraction and Interface Proposal

**Prepared for:** Kazi Tamim Nomany

**Date:** 2026-12-01

**Subject:** Assessment feedback on the Issue 23 proposal package
**Review status:** Feedback for consideration; not design approval or implementation authorization

## 1. Executive summary

The proposal is a strong, carefully scoped response to Issue 23. It addresses the requested abstract class, common versus subtype-specific fields and methods, inheritance versus interfaces, and an assessable UML class diagram set. Its distinction between data artifacts and processing components is especially useful, as is its explicit separation of current implementation from proposed future design.

The five class views, source field inventory, standalone report, and verification notes make the material reviewable. The package also avoids overstating its evidence: it distinguishes isolated design checks from tests that require implementation or integration.

Before implementation, I recommend clarifying several contract decisions: the meaning of `ObjectType`, the exact guarantees of the proposed abstract hook, where schema versioning belongs, how validation failures are represented, and how mutable metadata and run/session identity are handled. These are review questions, not reasons to discard the overall direction.

## 2. What is working well

1. **The proposal answers the issue directly.** It turns the issue's broad use of “global” into a useful distinction: fields common to each data-object instance, rather than a shared global value or singleton.
2. **The object/component boundary is clear.** Keeping `DataObject` separate from stages, telemetry, stores, adapters, and O1 matches the separation described in D02.01.
3. **The hierarchy is appropriately shallow.** Keeping the ten existing object categories as direct `DataObject` children avoids mixing modality-specific requirements into unrelated object types.
4. **Existing and proposed design elements are labeled.** In particular, the proposal does not present `ContractValidator`, `ProfileValidator`, `IngressAdapter`, or `ExecutionContext` as implemented runtime code.
5. **The diagrams and inventory support assessment.** Five UML class views, editable diagram sources, a standalone report, and a field inventory provide useful cross-checks against the prose.
6. **Verification limits are stated honestly.** The package records isolated ABC checks and source inspection without claiming that the pipeline, type checking, profile validation, hardware, or schema migration has been tested.

## 3. Feedback and decisions to resolve

### A. Keep “common field” distinct from “common value”

The explanation that “global” means common to each object instance is valuable. For clarity in later specifications and code reviews, describe `object_type` as a **category discriminator** or **object-kind tag**. It is a common field, but each concrete object has a different value. This also helps distinguish the project enum `ObjectType` from Python's built-in `type` and from a generic type annotation.

The current name can remain for compatibility; the recommendation is to define its semantics prominently and consistently, rather than silently rename it.

### B. State exactly what the abstract hook guarantees

Making `DataObject` inherit from `ABC` and marking `__post_init__` abstract would prevent direct construction of `DataObject` and of a subclass that does not implement the hook. It does **not**, by itself, guarantee that an overriding subclass calls `DataObject.__post_init__`, sets the correct category tag, or validates the object at runtime. The proposal already notes that the ABC does not prove semantic correctness; retaining that limitation in the implementation requirements would prevent overclaiming.

Consider adding a focused acceptance case for a concrete-looking subclass that overrides the hook but fails to preserve the required base behavior. Decide whether that case should be rejected by the design, or whether the rule is instead a documented subclass obligation enforced by tests and review. Also retain tests that verify all ten concrete types assign the expected discriminator.

### C. Resolve schema-version ownership against D02.01

D02.01 says contract objects should be versioned and validated. The proposal discusses component/profile versions and flags schema-version questions for review, but the proposed shared object fields do not identify where a contract object's schema version lives.

Please state whether versioning belongs on each serialized object, on the transport envelope, in a registry keyed by object category, or in another approved location. Also distinguish object-schema version from modality-profile version and component/configuration version. This can be a separate contract decision; it need not expand `DataObject` before the decision is made.

### D. Make the validation and adapter failure path concrete enough to assess

`ContractValidator` and `ProfileValidator` currently have the same illustrative `validate(frame) -> ValidationResult` signature. Explain their relationship—for example, whether a shared validator selects and invokes a profile validator—and how profile identity/version is selected. Define what makes a `ValidationResult` valid and whether it may contain issues while valid.

The proposal correctly identifies the unresolved choice between exceptions, structured failures, and degraded handling. Before implementation, select the observable contract for invalid frames and unknown profiles, and specify how an `IngressAdapter` reports that outcome without returning an ordinary valid `Observation`. This will make OBJ-10 and OBJ-18 testable without prescribing an unnecessary implementation detail.

### E. Define metadata copy/aliasing behavior without copying payloads blindly

The proposal correctly notes that default factories isolate new instances, while explicitly reusing a metadata instance can still alias mutable data. OBJ-16 expects mutable metadata to be isolated when a derived artifact is emitted, but the prose defers the emission policy.

Clarify which fields must be copied or treated as immutable when deriving an object, and whether nested payload data or external raw-evidence references are intentionally shared. Avoid making a blanket deep-copy requirement that could duplicate large payloads or break reference semantics. The desired ownership rule should be explicit before OBJ-16 is treated as an implementation acceptance test.

### F. Keep identity and run/session policy aligned with the referenced specifications

The proposal appropriately treats `run_id` and `session_id` as unresolved policy rather than claiming `trace_id` already satisfies them. Before implementation, decide how the proposed `ExecutionContext` reaches both artifacts and telemetry, when its values are required, and how one source frame associated with overlapping runs is represented.

Also make the identifier policy explicit in the implementation sequence. D02.01 calls for UUIDv7 `object_id` values in the stated L1 case, while the current helper uses UUID4. The proposal says derived objects receive new IDs and points to related Issue 22 work, but a reader should not infer that the proposal settles or changes the UUID policy. Preserve the distinction between source-native identity and SAR object identity, and record generated-value origin as a separate approved concern.

## 4. Scope and evidence notes

- The proposal's five class diagrams are a suitable response to Issue 23's request for class-diagram views. D02.01 separately lists component and sequence diagrams; the proposal explicitly defers those. That is a reasonable scope boundary for this issue, but the additional D02.01 artifacts should remain tracked as separate follow-up work.
- The package's issue snapshot records Issue 23 as open with no comments when checked on 2026-10-28. This report does not verify the current live GitHub issue state.
- The proposal is based on repository baseline `8c99abecd723a39370455ba9e27adca2cea872b1`. Reconcile that baseline with the target branch before any patch is applied.

## 5. Suggested decision checklist

For assessment, I recommend recording a decision for each of the following:

1. Accept or revise the eight common fields and ten shallow concrete categories.
2. Confirm `object_type` as a fixed per-instance category discriminator.
3. Approve the limited ABC guarantee and the expected subclass-hook behavior.
4. Identify where object-schema versioning and modality-profile versioning are represented.
5. Choose the validation failure and unknown-profile outcome contract.
6. Decide metadata ownership/copy rules and run/session context policy.
7. Confirm how the UUIDv7 requirement and Issue 22 identity work relate to this design.
8. Accept the five class views for Issue 23 while keeping D02.01's other UML artifacts as follow-up work.

## 6. Overall recommendation

Proceed with assessment of the proposal's overall architecture: a small shared data-object base, shallow concrete categories, metadata composition, and capability interfaces around processing boundaries are a coherent direction for the requirements presented. Treat the decisions in Section 3 as clarifications to resolve before implementation, and keep approval, task mapping, and code changes as distinct follow-up steps.

### Materials reviewed

- [Issue 23 proposal](docs/computational/proposals/issue-23/SAR_Object_Abstraction_and_Interface_Proposal_V1_2026-10-28.md)
- [D02.01 class and object model](docs/computational/D02.01_SAR_Computational_Class_and_Object_Model_V1_2026-07-27.md)
- [Issue snapshot](issue_snapshot.json)
- [Verification record](verification.json)
- [Field inventory](docs/assets/issue23/field_inventory.csv)
