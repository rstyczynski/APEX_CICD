**Design review passed. All three round-one findings are closed for design and test architecture.** Construction can proceed.

- **R1-H1 closed.** The revised design carries the selected Java and SQLcl paths into the maintained learner instructions. Native acceptance must run the actual E.29 read-only tool check from a fresh Bash shell, demonstrate the exact Java build passes, and exercise an incompatible selection.
- **R1-H2 closed.** The design checks GitHub API permissions by repository role and operation, and separately exercises Git HTTPS access with noninteractive `git ls-remote`. Acceptance covers API success with Git transport failure, read-only PR review, and refusal when receiver publication permission is missing.
- **R1-M1 closed.** Selected-stack readiness now requires the instance record, both native port bindings, container ownership, shared network and ORDS database pool settings to agree. The tests distinguish a two-instance contract case from a native wrong-endpoint refusal against the inspected stack.

I found no remaining design-exit defects. This read-only recheck covered baseline `d978eeb2` plus the working design corrections. Implementation, native execution and learner-facing output remain to be verified in the later phases.
