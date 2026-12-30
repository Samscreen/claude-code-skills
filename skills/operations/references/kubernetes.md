# Kubernetes

Read this for running workloads on Kubernetes or reviewing a cluster: versions and managed
clusters' support windows, Pod Security Standards and rolling them out, requests and
limits, probes, NetworkPolicy, Secrets and encryption at rest, RBAC, images by digest, the
Gateway API now that ingress-nginx is retired, Helm 4, and the CIS and NSA/CISA guides.

Building the image a Pod runs, its base, user and scanning, is `docker-containers`; the nodes'
own operating system is `linux`. The cloud account a managed cluster lives in is `cloud`, and
creating the cluster with Terraform or OpenTofu is `infrastructure-as-code`. Deploying to it
from CI is `git-workflows`' `ci-cd`.

## Rules

1. **Run a supported minor version, and upgrade one minor at a time before its end** (facts
   `k8s-supported`, `k8s-134-eol`).
2. **Enforce the Baseline standard on every application namespace, warn on Restricted, then
   enforce Restricted** (facts `k8s-pss-levels`, `k8s-pss-rollout`).
3. **Give every container requests, and a memory limit** (fact `k8s-resources`).
4. **A liveness probe checks only what a restart fixes;** readiness gates traffic (fact
   `k8s-probes`).
5. **Deny traffic by default with NetworkPolicy,** on a network plugin that enforces it (fact
   `k8s-netpol`).
6. **Encrypt Secrets at rest, and limit who can read them** (facts `k8s-secrets`,
   `k8s-encrypt`).
7. **Grant RBAC per namespace, with no wildcards and no everyday `cluster-admin`** (fact
   `k8s-rbac`).
8. **Deploy images by digest** (fact `k8s-digest`).
9. **New routing uses the Gateway API;** move off ingress-nginx (facts `k8s-ingress-nginx`,
   `k8s-ingress-frozen`).
10. **Move Helm 3 to Helm 4 before 2027-02-10** (facts `k8s-helm3`, `k8s-helm-current`).

### Versions and managed clusters

The project keeps release branches for the newest three minors, 1.38, 1.37 and 1.36 (fact
`k8s-supported`). 1.35 ends 2027-02-28 and 1.37 on 2027-10-28 (fact `k8s-eol-dates`). Managed
services run longer:

| Service | Standard support | After it |
|---|---|---|
| EKS | 14 months (fact `k8s-eks`) | 12 months extended, charged per cluster hour, then an automatic upgrade. A cluster made in the console skips the 12 months by default |
| AKS | 12 months (fact `k8s-aks`) | Long-term support: one more year, on the Premium tier only |
| GKE | 14 months (fact `k8s-gke`) | The Extended channel, up to 24 months in all |

1.34's standard support on EKS ended 2026-12-02 (fact `k8s-eks-134`). Read each release's
deprecations, and upgrade a test cluster first.

### Pod security

Baseline blocks known escalations and admits a Pod with no security settings; Restricted
follows current hardening practice (fact `k8s-pss-levels`). Namespace labels apply them:
`enforce` rejects, `audit` records and `warn` tells the user (fact `k8s-psa-modes`).

```bash
# Which running Pods would Baseline reject? Changes nothing.
kubectl label --dry-run=server --overwrite ns --all \
  pod-security.kubernetes.io/enforce=baseline
```

A workload that passes Restricted, with the namespace enforcing Baseline and warning on
Restricted:

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: shop
  labels:
    pod-security.kubernetes.io/enforce: baseline
    pod-security.kubernetes.io/enforce-version: v1.37
    pod-security.kubernetes.io/warn: restricted
    pod-security.kubernetes.io/audit: restricted
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: shop
spec:
  replicas: 2
  selector:
    matchLabels: {app: web}
  template:
    metadata:
      labels: {app: web}
    spec:
      automountServiceAccountToken: false
      securityContext:
        runAsNonRoot: true
        seccompProfile: {type: RuntimeDefault}
      containers:
        - name: web
          image: registry.example.com/web@sha256:<digest>
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities: {drop: [ALL]}
          resources:
            requests: {cpu: 100m, memory: 256Mi}
            limits: {memory: 256Mi}
          readinessProbe:
            httpGet: {path: /ready, port: 8000}
          livenessProbe:
            httpGet: {path: /healthz, port: 8000}
```

Once the warnings stop, set `enforce: restricted`. System namespaces stay Privileged or Baseline.

### Requests, limits and probes

- **Requests place a Pod; the kernel enforces limits:** a CPU limit throttles, a memory limit
  kills (fact `k8s-resources`). Set the memory limit to the request; skip a CPU limit unless a
  neighbor needs protecting.
- **Readiness** takes a Pod out of the Service; **liveness** restarts it, so it checks only the
  process, never a shared database (fact `k8s-probes`). A slow starter gets a startup probe.

### Network policies

Every Pod accepts all traffic until a policy selects it, and a policy does nothing without a
plugin that enforces it (fact `k8s-netpol`). Start each namespace with a deny-all, then allow
each flow, DNS included:

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: shop
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
```

### Secrets, RBAC and images

- **Secrets are stored unencrypted in etcd by default,** and anyone who can create a Pod in a
  namespace can read its Secrets (fact `k8s-secrets`). Configure a provider other than
  `identity`, ideally KMS (fact `k8s-encrypt`), or the managed service's envelope encryption;
  or keep secrets in an external store. Limit `create` on workloads as tightly as Secrets.
- **RBAC:** Roles and RoleBindings per namespace, no `*` verbs or resources, `cluster-admin`
  only for break-glass, and nobody in `system:masters` (fact `k8s-rbac`). Watch the `escalate`,
  `bind` and `impersonate` verbs.
- **Images:** a digest names one image; a tag can move (fact `k8s-digest`). Pin by digest and
  let a bot move it, as `docker-containers` describes.

### Routing and packages

- **ingress-nginx retired in March 2026,** with no fixes since (fact `k8s-ingress-nginx`). The
  Ingress API stays, frozen, and the project recommends Gateway (fact `k8s-ingress-frozen`).
  Use the Gateway API, newest v1.7.0 (fact `k8s-gateway`), or another maintained controller.
- **Helm 4** is at v4.3.2 (fact `k8s-helm-current`). Helm 3's security fixes end 2027-02-10
  (fact `k8s-helm3`). Pin chart versions, and review `helm template` output.

### Benchmarks

The CIS Kubernetes Benchmark is at v2.1.0 (fact `k8s-cis`); use a scanner that names the
version it checks, and link rather than copy (fact `cloud-cis-license`). The NSA/CISA Kubernetes
Hardening Guide is still v1.2, from August 2022 (fact `k8s-nsa`).

## Mistakes

- **Enforcing Restricted at once** on existing workloads. Dry-run, warn, then enforce.
- **A liveness probe that calls the database.** One slow database restarts every replica.
- **A NetworkPolicy on a plugin that ignores it.**
- **base64 taken as encryption.** A Secret is only encoded.
- **New ingress-nginx annotations,** or Helm 3 assumed supported past 2027-02-10.

## Audit

Severity uses the standard's status words.

| Check | What to look for | Severity | Fix |
|---|---|---|---|
| Unsupported version | `kubectl version` against the supported minors | `BLOCKER` past support; `GAP` within three months | Upgrade a minor at a time (rule 1) |
| Pod Security | Application namespaces without `enforce` labels | `GAP` | Baseline enforced, Restricted warned (rule 2) |
| Privileged workloads | `privileged: true`, `hostPath`, `hostNetwork` in app namespaces | `BLOCKER` | Remove them (rule 2) |
| Resources | Containers without requests or a memory limit | `GAP` | Set them (rule 3) |
| Network | Namespaces with no NetworkPolicy | `GAP` | Deny-all, then allows (rule 5) |
| Secrets at rest | `identity` first, or no encryption configuration | `GAP` | An encryption provider or KMS (rule 6) |
| RBAC | `*` in rules; people bound to `cluster-admin`; `system:masters` | `GAP` | Namespaced, named permissions (rule 7) |
| Images | Tags, `latest` | `GAP` | Digests (rule 8) |
| Retired components | The ingress-nginx controller; Helm 3 | `DRIFT` | Gateway API; Helm 4 (rules 9, 10) |

## Why

### Supported versions

- **The reason:** a minor past its end gets no security fixes, and a managed service upgrades it
  for you, or charges more to wait (facts `k8s-eks`, `k8s-aks`).
- **What it costs:** three upgrades a year, each tested.

### Pod security in stages

- **The reason:** a Pod with no security settings passes Baseline and fails Restricted, so
  enforcing Restricted at once breaks working workloads. The documented path warns first (fact
  `k8s-pss-rollout`).
- **When to choose differently:** new workloads can enforce Restricted from day one.

### Limits, policies and secrets

- **The reason:** each default is open: no limits, all traffic allowed, Secrets unencrypted
  (rules 3, 5, 6). A leak or a compromise spreads as far as the defaults let it.
- **What it costs:** a low memory limit gets killed, and a deny-all forgets DNS: measure first.

### Gateway API and Helm 4

- **The reason:** a retired controller gets no security fixes, nor will Helm 3 after its end.
- **What others do:** many moved to another Ingress controller, which works while Ingress stays.

## Facts

Versions, dates and defaults, each named elsewhere by its ID. Checked 2026-12-03.

| ID | Fact | Source | Quote | Checked | Check by |
|---|---|---|---|---|---|
| `k8s-supported` | Newest three minors: 1.38, 1.37, 1.36 | [Releases](https://kubernetes.io/releases/) | "the most recent three minor releases (1.38, 1.37, 1.36)" | 2026-12-24 | 2027-03-24 |
| `k8s-134-eol` | 1.34 ended 2026-10-27 | [Releases](https://kubernetes.io/releases/) | "1.34 1.34.13 2026-10-27" | 2026-12-03 | 2027-06-03 |
| `k8s-eol-dates` | 1.35 ends 2027-02-28; 1.37 ends 2027-10-28 | [Patch releases](https://kubernetes.io/releases/patch-releases/) | "the End of Life date for Kubernetes 1.35 is Feb 28, 2027" and "the End of Life date for Kubernetes 1.37 is Oct 28, 2027" | 2026-12-03 | 2027-03-03 |
| `k8s-pss-levels` | Baseline admits a default Pod; Restricted hardens | [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) | "Allows the default (minimally specified) Pod configuration." and "Heavily restricted policy" | 2026-12-03 | 2027-06-03 |
| `k8s-psa-modes` | `enforce` rejects | [Pod Security Admission](https://kubernetes.io/docs/concepts/security/pod-security-admission/) | "Policy violations will cause the pod to be rejected." | 2026-12-03 | 2027-06-03 |
| `k8s-pss-rollout` | Enforce Baseline, warn and audit Restricted | [Namespace labels](https://kubernetes.io/docs/tasks/configure-pod-container/enforce-standards-namespace-labels/) | "does not meet the restricted policy requirements" and "kubectl label --dry-run=server --overwrite ns --all" | 2026-12-03 | 2027-06-03 |
| `k8s-resources` | CPU limits throttle; memory limits kill | [Resources](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) | "cpu limits are enforced by CPU throttling" and "memory limits are enforced by the kernel with out of memory (OOM) kills" | 2026-12-03 | 2027-06-03 |
| `k8s-probes` | A careless liveness probe cascades | [Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) | "Incorrect implementation of liveness probes can lead to cascading failures." | 2026-12-03 | 2027-06-03 |
| `k8s-netpol` | Pods accept all traffic by default; policies need a plugin | [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/) | "By default, a pod is non-isolated for ingress" and "without a controller that implements it will have no effect" | 2026-12-03 | 2027-06-03 |
| `k8s-secrets` | Secrets are unencrypted by default, and Pod creators can read them | [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/) | "by default, stored unencrypted" and "anyone who is authorized to create a Pod" | 2026-12-03 | 2027-06-03 |
| `k8s-encrypt` | The `identity` provider doesn't encrypt | [Encrypting data at rest](https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/) | "the default identity provider does not provide any confidentiality protection" | 2026-12-03 | 2027-06-03 |
| `k8s-rbac` | No wildcards, no everyday `cluster-admin` | [RBAC good practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/) | "Avoid providing wildcard permissions when possible" and "should not use cluster-admin accounts except where specifically needed" | 2026-12-03 | 2027-06-03 |
| `k8s-digest` | Digests are immutable; tags move | [Images](https://kubernetes.io/docs/concepts/containers/images/) | "Digests are hashes of the image's content, and are immutable." | 2026-12-03 | 2027-06-03 |
| `k8s-ingress-nginx` | ingress-nginx retired in 2026-03 | [Kubernetes blog](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) | "In March 2026, Ingress NGINX maintenance will be halted" | 2026-12-03 | 2027-12-03 |
| `k8s-ingress-frozen` | The Ingress API is frozen; Gateway recommended | [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/) | "The Kubernetes project recommends using Gateway instead of Ingress." and "The Ingress API has been frozen." | 2026-12-03 | 2027-06-03 |
| `k8s-gateway` | Gateway API's newest tag is v1.7.0 | `git ls-remote --tags https://github.com/kubernetes-sigs/gateway-api` | `refs/tags/v1.7.0` | 2026-12-03 | 2027-03-03 |
| `k8s-helm-current` | Helm's newest tag is v4.3.2 | `git ls-remote --tags https://github.com/helm/helm` | `refs/tags/v4.3.2` | 2026-12-03 | 2027-03-03 |
| `k8s-helm3` | Helm 3 security fixes end 2027-02-10 | [Helm blog](https://helm.sh/blog/helm-v3-end-of-life/) | "Security fixes end February 10th, 2027" | 2026-12-03 | 2027-03-03 |
| `k8s-eks` | EKS: 14 months, then 12 extended; off by default in the console | [EKS versions](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html) | "it enters extended support for the next 12 months" and "In the AWS console, the default is STANDARD" and "the default is EXTENDED" | 2026-12-29 | 2027-06-29 |
| `k8s-eks-134` | 1.34's EKS standard support ended 2026-12-02 | [EKS versions](https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html) | "1.34 August 27, 2025 October 2, 2025 December 2, 2026" | 2026-12-03 | 2027-06-03 |
| `k8s-aks` | AKS: 12 months, then LTS on Premium | [AKS versions](https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions), [LTS](https://learn.microsoft.com/en-us/azure/aks/long-term-support) | "AKS follows a 12-month support policy" and "one additional year of long-term support" and "Enabling LTS requires moving your cluster to the Premium tier" | 2026-12-03 | 2027-06-03 |
| `k8s-gke` | GKE: 14 months, up to 24 on Extended | [Release channels](https://cloud.google.com/kubernetes-engine/docs/concepts/release-channels) | "After the 14-month standard support period" and "up to 24 months" | 2026-12-03 | 2027-06-03 |
| `k8s-cis` | CIS Kubernetes Benchmark is at v2.1.0 | [CIS Kubernetes](https://www.cisecurity.org/benchmark/kubernetes) | "Kubernetes (2.1.0)" | 2026-12-03 | 2027-03-03 |
| `k8s-nsa` | NSA/CISA guide v1.2, August 2022, is the latest | [Kubernetes blog](https://kubernetes.io/blog/2021/10/05/nsa-cisa-kubernetes-hardening-guidance/) | "Version 1.2 outlines a number of recommendations" | 2026-12-03 | 2027-12-03 |

## Sources

| Source | Used for | License |
|---|---|---|
| [Kubernetes docs and blog](https://kubernetes.io/) | Everything not listed below | CC BY 4.0: our own words, short quotes |
| Helm's blog and tags; AWS, Microsoft and Google docs | Helm; managed clusters' support | Short quotes |
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | The version only | CC BY-NC-SA 4.0: linked, never adapted |
| Research R15 and R15b | Leads, each checked again at its source | Our own |
