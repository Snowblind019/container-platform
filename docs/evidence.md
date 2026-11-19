# Evidence

Phases 0 to 5 ran in GitHub Codespaces. Phases 6 to 12 ran on a k3d practice cluster in Codespaces, where each node is a container. Phases 13 and 14 ran on three KVM virtual machines at home.

## Phase 0: Setup

![S01: milestone](img/s01-milestone.png)
<!-- ![S02: codespace docker](img/s02-codespace-docker.png) -->

## Phase 1: First image

<!-- ![S03: first build](img/s03-first-build.png) -->
<!-- ![S04: first run](img/s04-first-run.png) -->
<!-- ![S05: image history](img/s05-image-history.png) -->

## Phase 2: A better image

<!-- ![S06: trivy before](img/s06-trivy-before.png) -->
<!-- ![S07: image size compare](img/s07-image-size-compare.png) -->
<!-- ![S08: nonroot readonly](img/s08-nonroot-readonly.png) -->
<!-- ![S09: trivy after](img/s09-trivy-after.png) -->

## Phase 3: Compose

<!-- ![S10: compose ps](img/s10-compose-ps.png) -->
<!-- ![S11: api working](img/s11-api-working.png) -->
<!-- ![S12: data survives](img/s12-data-survives.png) -->

## Phase 4: Docker drills

<!-- ![S13: dr1 bad command](img/s13-dr1-bad-command.png) -->
<!-- ![S14: dr2 permissions](img/s14-dr2-permissions.png) -->
<!-- ![S15: dr3 network](img/s15-dr3-network.png) -->
<!-- ![S16: dr4 bind address](img/s16-dr4-bind-address.png) -->
<!-- ![S17: dr5 volume gone](img/s17-dr5-volume-gone.png) -->
<!-- ![S18: dr6 secret in layer](img/s18-dr6-secret-in-layer.png) -->
<!-- ![S19: dr7 oom](img/s19-dr7-oom.png) -->

## Phase 5: CI pipeline

<!-- ![S20: ci green](img/s20-ci-green.png) -->
<!-- ![S21: ghcr package](img/s21-ghcr-package.png) -->
<!-- ![S22: ci blocked](img/s22-ci-blocked.png) -->
<!-- ![S23: image attestations](img/s23-image-attestations.png) -->

## Phase 6: Practice cluster

<!-- ![S24: k3d cluster](img/s24-k3d-cluster.png) -->
<!-- ![S25: k3d nodes](img/s25-k3d-nodes.png) -->
<!-- ![S26: k3d system pods](img/s26-k3d-system-pods.png) -->
<!-- ![S27: k3d memory](img/s27-k3d-memory.png) -->

## Phase 7: First workload

<!-- ![S28: kubectl diff](img/s28-kubectl-diff.png) -->
<!-- ![S29: pods not ready](img/s29-pods-not-ready.png) -->
<!-- ![S30: readiness events](img/s30-readiness-events.png) -->

## Phase 8: Database

<!-- ![S31: pvc bound](img/s31-pvc-bound.png) -->
<!-- ![S32: migrate job](img/s32-migrate-job.png) -->
<!-- ![S33: api ready](img/s33-api-ready.png) -->
<!-- ![S34: data survives pod delete](img/s34-data-survives-pod-delete.png) -->
<!-- ![S35: cronjob run](img/s35-cronjob-run.png) -->

## Phase 9: Getting traffic in

<!-- ![S36: endpointslices](img/s36-endpointslices.png) -->
<!-- ![S37: ingress](img/s37-ingress.png) -->
<!-- ![S38: https from host](img/s38-https-from-host.png) -->
<!-- ![S39: smoke pass](img/s39-smoke-pass.png) -->

## Phase 10: Updates and scaling

<!-- ![S40: rolling update](img/s40-rolling-update.png) -->
<!-- ![S41: rollback](img/s41-rollback.png) -->
<!-- ![S42: hpa scaling](img/s42-hpa-scaling.png) -->
<!-- ![S43: drain no downtime](img/s43-drain-no-downtime.png) -->

## Phase 11: Lock it down

<!-- ![S44: pod security rejected](img/s44-pod-security-rejected.png) -->
<!-- ![S45: default deny](img/s45-default-deny.png) -->
<!-- ![S46: allowed paths](img/s46-allowed-paths.png) -->
<!-- ![S47: rbac can i](img/s47-rbac-can-i.png) -->
<!-- ![S48: pod locked down](img/s48-pod-locked-down.png) -->
<!-- ![S49: image digest](img/s49-image-digest.png) -->

## Phase 12: Kubernetes drills

<!-- ![S50: k1 crashloop](img/s50-k1-crashloop.png) -->
<!-- ![S51: k2 image pull](img/s51-k2-image-pull.png) -->
<!-- ![S52: k3 missing secret](img/s52-k3-missing-secret.png) -->
<!-- ![S53: k4 readiness](img/s53-k4-readiness.png) -->
<!-- ![S54: k5 selector](img/s54-k5-selector.png) -->
<!-- ![S55: k6 oomkilled](img/s55-k6-oomkilled.png) -->
<!-- ![S56: k7 pending](img/s56-k7-pending.png) -->
<!-- ![S57: k8 volume node](img/s57-k8-volume-node.png) -->
<!-- ![S58: k9 dns blocked](img/s58-k9-dns-blocked.png) -->
<!-- ![S59: k10 ingress](img/s59-k10-ingress.png) -->
<!-- ![S60: k11 node down](img/s60-k11-node-down.png) -->
<!-- ![S61: k12 psa blocked](img/s61-k12-psa-blocked.png) -->

## Phase 13: Real cluster at home

<!-- ![S62: libvirt network](img/s62-libvirt-network.png) -->
<!-- ![S63: vms running](img/s63-vms-running.png) -->
<!-- ![S64: kvm nodes ready](img/s64-kvm-nodes-ready.png) -->
<!-- ![S65: kvm system pods](img/s65-kvm-system-pods.png) -->
<!-- ![S66: kvm smoke pass](img/s66-kvm-smoke-pass.png) -->
<!-- ![S67: vxlan capture](img/s67-vxlan-capture.png) -->
<!-- ![S68: vm power off](img/s68-vm-power-off.png) -->
<!-- ![S69: secret plaintext](img/s69-secret-plaintext.png) -->
<!-- ![S70: secret encrypted](img/s70-secret-encrypted.png) -->
<!-- ![S71: kube bench](img/s71-kube-bench.png) -->

## Phase 14: Rebuild and no-notes round

<!-- ![S72: rebuild time](img/s72-rebuild-time.png) -->
<!-- ![S73: smoke after rebuild](img/s73-smoke-after-rebuild.png) -->
<!-- ![S74: no notes app](img/s74-no-notes-app.png) -->
