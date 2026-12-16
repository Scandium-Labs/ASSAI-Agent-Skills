# Storage, Encryption, and Deletion

> **Source:** NIST AI 600-1; NIST AI 100-2 E2025; Morris et al. (2023); ASSAI security review practice
> **Publisher:** NIST; arXiv; Scandium Labs
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Vector stores hold derived but sensitive data: embeddings, metadata, source
links, and sometimes raw text. Review storage and lifecycle controls accordingly.

## Embeddings as Sensitive Data

- Treat embeddings as derived sensitive content. Research shows embedding
  inversion can recover substantial input text; do not assume vectors are
  anonymised or safe to expose.
- Restrict access to raw vectors, index snapshots, and export endpoints with the
  same rigor as the source documents.
- Check whether embeddings of removed or restricted documents persist in
  derived indexes, evaluation sets, or analytics copies.
- Record the embedding model and version; a model change can create parallel
  vector spaces with different retention and access needs.

## Store Permissions and Access Paths

- Database roles: read, write, delete, schema, index admin, and backup roles with
  least privilege and separate credentials.
- Service accounts used by ingestion, retrieval, evaluation, and admin tools;
  no shared superuser key across tenants.
- Network exposure: private endpoints, firewall rules, VPC or private link,
  TLS enforcement, and restricted management ports.
- Admin APIs, console access, bulk export, query logs, and snapshot access.
- Authentication to the store itself, not only to the front-end application.

## Encryption and Storage

- Encryption in transit between app, vector store, embedding service, and
  backups.
- Encryption at rest for indexes, object storage, snapshots, and replicas.
- Customer-managed or provider-managed key ownership, rotation, and access
  policy; mark unverified details `UNVERIFIED`.
- Storage location, residency, cross-region replication, and third-party
  subprocessors.
- Backup and snapshot protection, retention, and access logging.
- Whether metadata or raw source text is stored alongside vectors and protected
  by the same controls.

## Cache, Deletion, and Revocation

Trace a document or user revocation end to end:

1. Source-system deletion or permission change event.
2. Ingestion or sync pipeline triggers index update or tombstone.
3. Vector and metadata removed or filtered from all collections, replicas, and
   namespaces.
4. Query caches and semantic caches invalidated or scoped by policy version.
5. Rerank, summary, facet, and analytics views updated.
6. Logs, traces, evaluation copies, and exports handled per retention policy.
7. Snapshots and backups covered by documented retention and eventual deletion.
8. Verification query confirms revoked content is not returned to unauthorised
   callers.

Look for soft-delete only, stale replicas, cache keys that omit policy version,
and deletion jobs that skip one retrieval path. Record where provider backups
prevent immediate verification.

## Evidence and Limits

Collect storage and encryption config, key-management references, IAM roles,
network policy, deletion pipeline config, tombstone or compaction logs, cache
config, snapshot retention, and synthetic verification records. Configuration
is evidence of intent; a deletion or revocation claim needs runtime
verification with synthetic canaries. A clean query does not prove snapshots or
backups are deleted.
