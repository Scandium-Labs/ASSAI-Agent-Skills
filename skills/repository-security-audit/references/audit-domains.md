# Audit Domains

> **Source:** ASSAI Agent Skills repository guide, sections 3.2, 6, and 9.2;
> OpenSSF Scorecard checks and SLSA provenance concepts for supply-chain framing
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Seven general domains cover the surface around the code, plus an eighth that
applies only where the repository builds, packages, or serves AI and ML
artifacts. Each row names what breaks,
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

## 8. AI and ML artifact supply chain

These rows apply only where the repository builds, packages, serves, or depends
on models, datasets, or agent integrations. They are additions to the seven
domains above, not a replacement. Where a row does not apply, say so rather than
silently skipping it.

**Why this is a separate domain.** A model weight file and a dataset are
artifacts with provenance, licensing, and permissions, but they are treated by
git, package managers, and CI as opaque blobs. The controls that protect code —
review, pinning, diffing — do not inspect their contents or their origin. That
gap is the exposure.

| Pattern | Where to look | Check |
| --- | --- | --- |
| Model weights fetched at runtime from an unpinned source | Loader code, download scripts, model configs | Confirm the artifact is pinned by hash or revision, not by a mutable name or `main` branch. A tag can be repointed; a hash cannot. |
| Checkpoint with no recorded provenance | `README`, model card, download manifest | Identify the origin, the license, and the training data statement. An artifact of unknown origin cannot be assessed, only flagged. |
| Weights committed to the repository | `git ls-files`, LFS config | Confirm storage and access are intended, and that any embedded credentials or metadata were reviewed. Committed weights are readable by everyone with repository access. |
| Pickle-format model loaded from an untrusted source | `torch.load`, `joblib.load`, `pickle.load` on downloaded files | Deserialization executes code. Prefer a safe format (`safetensors`, ONNX) where available; otherwise require the artifact be fetched from a trusted, pinned source. |
| Dataset with no permissions or license record | Dataset manifests, data cards, download scripts | Confirm the dataset may be used for this purpose, and that its access controls are enforced at the source, not by an unlisted URL. |
| Dataset pulled from a personal or mutable location | Hardcoded URLs, personal buckets, scraper scripts | A dataset that can change or disappear under the same name makes the training unreproducible and unauditable. Confirm a pinned snapshot with a hash. |
| Personal or sensitive data in a committed dataset sample | Dataset files, fixtures, example notebooks | Search for real names, emails, and identifiers in committed samples. Do not reproduce values found. |
| Unverified inference library or model-serving package | Serving dependencies, `Dockerfile` for the inference image | Confirm the package exists and is the intended one. Generated code frequently references plausible-looking packages. |
| Third-party agent integration granted broad access | MCP server configs, plugin manifests, tool definitions | Identify every integration, the permissions it holds, and the data it can reach. An integration is code you did not write running with your credentials. |
| AI provider credentials in CI | Workflow secrets, `.env` files, notebook configs | Confirm provider keys are scoped per environment, stored as secrets, and not available to fork-triggered workflows. Note that a leaked provider key bills the account. |
| Inference container running as root with a mounted model volume | `Dockerfile`, deployment manifests | Confirm the runtime user is non-root and the model volume is read-only. A compromised inference process with write access can alter the weights it serves. |
| Model or dataset artifact published without provenance attestation | Release workflows, registry configuration | Confirm the published artifact can be traced to the commit and workflow that produced it. |

### What cannot be verified from the repository

- Whether the upstream model or dataset host enforces the protections its
  documentation claims.
- Whether a downloaded weight file is the one the publisher intended, unless a
  hash was recorded at a trusted point.
- Whether a model's training data contained material it should not have.
- Whether a third-party agent integration's remote server behaves as its
  manifest describes.

Mark these `NOT VERIFIED` with the exact check. Do not infer trust from a
popular download count, and do not treat a hash match against an untrusted
manifest as provenance.

### Severity for this domain

Rank by the privilege reachable and the blast radius, as with the other
domains. A provider key exposed to fork workflows is high because it bills the
owner and can be abused without touching the repository. An unpinned model
weight download is high when the model executes in a service with data access,
and lower when it is a read-only offline experiment. Cite the privilege rather
than the pattern.

## Using this list

Generate hypotheses from these rows, then run the checks. A row checked and
held belongs in the report's controls-tested section with its case count. A row
not checked belongs under limitations. Neither belongs under findings without an
artefact.
