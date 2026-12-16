# Audit Domains

> **Source:** ASSAI Agent Skills repository guide, sections 3.2, 6, and 9.2;
> OpenSSF Scorecard checks and SLSA provenance concepts for supply-chain framing
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Seven domains cover the surface around the code. Each row names what breaks,
where to look, and the check that confirms it. A row is a hypothesis until the
check is run.

Rank findings by the privilege reachable from the defect, not by how alarming the
pattern sounds. An unpinned action in a read-only lint job is low; the same in a
release job holding a publish token is high.

## 1. CI/CD pipeline

| Pattern | Where to look | Check |
| --- | --- | --- |
| `pull_request_target` executing PR head code | Workflow triggers plus the checkout step | Confirm whether the job checks out and runs the fork's code. If it does, the fork controls what runs with the job's token. |
| Script injection via expression expansion | `run:` blocks containing `${{ }}` of event fields | Identify each interpolated value. PR title, branch name, and commit message are attacker-controlled. |
| Over-broad permissions | `permissions:` at workflow and job level | Compare against what the job does. Write scope in a job that runs untrusted install steps is a finding. |
| Secrets reachable from fork workflows | Secret references in PR-triggered jobs | Confirm the secret cannot reach a fork-triggered run. |
| Floating action tags in a privileged job | `uses:` references using a tag or branch | Confirm full-length SHA pins where the job holds write or secrets. |
| Self-hosted runner on a public repository | Runner labels on PR-triggered jobs | Confirm forks cannot schedule onto a runner holding credentials. |
| Deployment trigger from a PR | Deployment or release workflows | Confirm only merged, reviewed commits can deploy. |
| Workflow disabled or conditional | `if:` conditions and platform state | A workflow that never runs is not a live risk. Confirm it runs before rating it. |

## 2. Dependencies and supply chain

| Pattern | Where to look | Check |
| --- | --- | --- |
| Missing lockfile | Build configuration and repository files | Confirm reproducible resolution. Without a lockfile, pinning in the manifest is illusory. |
| Known-vulnerable versions | Lockfile resolved versions | Run the ecosystem audit command, verified for the stack, and report actual output. |
| Install-time code execution | Postinstall hooks in direct and transitive dependencies | Read the hooks and confirm what they touch during install in CI. |
| Unresolved or typosquatted package | Unfamiliar names in manifests | Confirm the package exists and is maintained. Report an unresolved reference as unverified, not as malicious. |
| Unpinned ranges in a published package | Manifest ranges for the package being published | A library cannot lock its consumers' resolution; state this rather than treating it as a defect. |
| Publish token scope | Release workflows and registry configuration | Confirm the token is scoped to one package and stored as a secret, not inlined. |

## 3. Secrets hygiene

| Pattern | Where to look | Check |
| --- | --- | --- |
| Committed credential | Tracked files, including ignored-but-committed paths | Check `git ls-files`; an ignore rule does not untrack. |
| Credential in history only | Commits before removal | A secret removed in HEAD is still compromised. Rotation is required; rewriting is separate. |
| Secret in build or test fixtures | Test data, seed scripts, examples | Search fixtures separately from source. |
| Secret echoed in CI logs | Debug output, `set -x`, verbose error handling | Confirm no step prints environment values. |
| Secret passed to an untrusted step | Secret references in a job that runs third-party code | Confirm scope: which step, which job, which trigger. |

Never reproduce a secret value and never test one against a live service.

## 4. Containers

| Pattern | Where to look | Check |
| --- | --- | --- |
| Floating base image | `FROM` lines | Confirm a digest or a maintained tag. `latest` is a finding. |
| Running as root | Missing `USER` | Confirm the runtime user is non-root. |
| Build context leaking secrets | `COPY . .` without `.dockerignore` | Check the ignore file covers `.env`, `.git`, keys, and local config. |
| Secret baked into a layer | `ARG`/`ENV` holding credentials, build-time authenticated downloads | A layer cannot be un-baked; confirm secrets are mounted at runtime. |
| Single-stage build shipping toolchains | Multi-stage absence | Confirm build tooling does not ship in the final image. |
| Missing healthcheck | Image definition | Hardening note, low severity. Do not rank above a real defect. |

## 5. Infrastructure as code

| Pattern | Where to look | Check |
| --- | --- | --- |
| Wildcard IAM | `Action: "*"`, `Resource: "*"`, principal wildcards | Confirm scope is narrowed or a compensating control exists. |
| Public exposure by default | Bucket policies, security group ingress | Confirm no `0.0.0.0/0` on a sensitive port and no public read on a data store. |
| Secrets in IaC | Variable defaults, state files, committed `tfvars` | Confirm secrets come from a manager, and state is remote and encrypted. |
| Unencrypted storage | Storage and database resources | Confirm encryption at rest is set, not assumed from the provider default. |
| State without locking or encryption | Backend configuration | Confirm remote state with locking. |

## 6. Repository configuration and process

| Pattern | Where to look | Check |
| --- | --- | --- |
| No SECURITY.md | Repository root | Low severity, but it is the disclosure path. |
| No CODEOWNERS on sensitive paths | `.github/CODEOWNERS` | Confirm review is required on workflow and IaC paths, not just present on unrelated paths. |
| Branch protection unverified | Not in files | Mark `NOT VERIFIED` with the exact check, unless the user authorises reading settings. |
| No automated dependency updates | Dependabot or equivalent configuration | Confirm a configuration exists and targets the ecosystems present. |
| Hand-assembled release artifacts | Release workflow and tags | Confirm releases are built by CI from a tagged commit. |

Do not infer branch protection from a `CODEOWNERS` file. They are independent
controls.

## 7. AI-generated content risk

Where the repository is substantially agent-generated:

- Treat agent-authored workflows, Dockerfiles, and IaC as untrusted input. They
  were generated, not reviewed, and should be read like third-party code.
- Check for the defaults agents favour: broad `permissions:`, wildcard IAM,
  `0.0.0.0/0` ingress, `latest` base images, and unpinned actions.
- Verify every `uses:` reference and dependency actually exists. Generated
  references can be plausible and nonexistent.
- Review multi-step setup scripts the author cannot fully explain. They bypass
  normal review intuition because each line looks reasonable.

## Using this list

Generate hypotheses from these rows, then run the checks. A row checked and
held belongs in the report's controls-tested section with its case count. A row
not checked belongs under limitations. Neither belongs under findings without an
artefact.
