# Awesome-SLO-Reliability-Management

# Top SLO & Reliability Management Ecosystem

**Curated List of SaaS Products & Open-Source GitHub Projects**  
*Focused on Service Level Objectives (SLOs), Service Level Indicators (SLIs), Error Budget Tracking, Burn-Rate Alerting, OpenSLO Standards & Incident Reliability*  
**Last updated: December 2026**

This repository tracks notable **SaaS platforms** and **open-source projects** for **SLO & Reliability Management**. These tools help Site Reliability Engineers (SREs) and platform teams define Service Level Indicators (SLIs) and Service Level Objectives (SLOs), calculate real-time error budgets, trigger multi-window multi-burn-rate alerts, codify SLO-as-Code specifications, and link reliability metrics to incident response.

**Examples** include Dynatrace Service Level Objectives (SLOs), Nobl9, Sloth, Blameless, Datadog SLOs, Honeycomb SLOs, New Relic SLOs, Grafana SLO, incident.io, and Rootly (the category leaders).

**Open-source emphasis**: This section is heavily expanded with every major active project for SLO-as-Code generators, OpenSLO tooling, Prometheus/VictoriaMetrics burn-rate calculators, reliability scorecards, chaos engineering validation, and open-source incident management platforms — ideal for SREs, platform engineers, DevOps teams, and observability architects.

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saashosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

- **[Dynatrace Service Level Objectives (SLOs)](https://dynatrace.com)**  
  AI-powered SLO management built into Dynatrace combining real-time SLI evaluation, error budget burn-rate alerting, and Davis AI automated root-cause analysis.

- **[Nobl9](https://nobl9.com)**  
  Dedicated enterprise Service Level Objective platform aggregating SLIs from 30+ observability tools to track error budgets, burn rates, and business reliability goals.

- **[Blameless](https://blameless.com)**  
  End-to-end SRE and incident management platform uniting SLO error budget policies, automated incident workflows, Slack war rooms, and blameless retrospectives.

- **[Datadog Service Level Objectives (SLOs)](https://datadoghq.com)**  
  Integrated SLO tracking and error budget alerting built atop Datadog monitors, APM traces, logs, and synthetic checks with executive reliability reporting.

- **[Honeycomb SLOs](https://honeycomb.io)**  
  High-cardinality observability and SLO platform featuring BubbleUp anomaly detection to instantly pinpoint which attributes are burning through an error budget.

- **[New Relic Service Level Management](https://newrelic.com)**  
  Full-stack observability SLO suite automating SLI baseline recommendations, compliance dashboards, and burn-rate alerts across microservices.

- **[Grafana Cloud SLO](https://grafana.com)**  
  Managed SLO-as-Code and UI-driven reliability tool generating Prometheus recording rules, multi-window burn-rate alerts, and Grafana SLO dashboards.

- **[incident.io](https://incident.io)**  
  Modern Slack-native incident response and reliability platform automating incident triage, status pages, on-call rotations, and post-incident learning.

- **[Rootly](https://rootly.com)**  
  Automated incident management and SRE reliability platform streamlining war-room orchestration, SLO-linked incident workflows, and automated postmortems.

- **[Google Cloud Service Monitoring (Cloud Operations SLOs)](https://google.com)**  
  Managed Google Cloud SRE tooling for defining availability and latency SLOs across GKE, Cloud Run, App Engine, and Istio service meshes.

## Open-Source GitHub Projects

- **[Sloth](https://github.com)**  
  Easy-to-use, production-ready open-source Prometheus SLO generator that compiles simple YAML specs into Google SRE multi-window, multi-burn-rate recording and alert rules.

- **[OpenSLO (`OpenSLO/OpenSLO` & `OpenSLO/oslo`)](https://github.com)**  
  Vendor-neutral open-source specification and CLI validation toolkit standardizing SLO definitions as declarative YAML across observability backends.

- **[Pyrra](https://github.com)**  
  Open-source tool and Kubernetes CRD/UI making SLOs with Prometheus simple, manageable, and accessible with automatic burn-rate alerts and error budget visualizations.

- **[Prometheus (`prometheus/prometheus`)](https://github.com)**  
  CNCF graduated time-series monitoring engine forming the foundational metric and recording-rule backend for open-source SLI/SLO evaluation.

- **[Grafana (`grafana/grafana`)](https://github.com)**  
  Industry-standard open-source visualization platform providing rich SLO error-budget gauges, burn-rate charts, and multi-source reliability dashboards.

- **[Coroot](https://github.com)**  
  Open-source eBPF-powered observability and APM platform with built-in availability and latency SLO tracking, automated root-cause analysis, and deployment correlation.

- **[Keptn](https://github.com)**  
  CNCF open-source cloud-native application lifecycle and SLO orchestration framework automating pre-deployment and post-deployment SLI/SLO quality gates on Kubernetes.

- **[Flagger](https://github.com)**  
  CNCF progressive delivery operator for Kubernetes that automates canary and blue/green rollouts gated by real-time Prometheus/OpenTelemetry SLI/SLO metrics.

- **[Argo Rollouts](https://github.com)**  
  CNCF Kubernetes controller enabling automated canary analysis and instant rollbacks whenever error-rate or latency SLIs breach defined thresholds.

- **[Grafana OnCall](https://github.com)**  
  Developer-friendly open-source incident response and on-call management tool routing SLO burn-rate alerts to Slack, Teams, SMS, and phone escalations.

- **[GoAlert](https://github.com)**  
  Open-source on-call scheduling, automated escalation, and incident notification platform built by Target for 24/7 SRE reliability teams.

- **[Dispatch (Netflix)](https://github.com)**  
  Open-source crisis and incident management orchestration framework (incident.io/Blameless alternative) automating Slack war rooms, postmortem docs, and tickets.

- **[Keep](https://github.com)**  
  Open-source alert management and AIOps platform acting as a central reliability hub to deduplicate, correlate, and automate SLO burn-rate alerts.

- **[OneUptime](https://github.com)**  
  Complete open-source reliability platform uniting uptime/SLI probing, public status pages, incident management, on-call rotations, and telemetry.

- **[Uptime Kuma](https://github.com)**  
  Self-hosted open-source availability monitor and status page generator ideal for tracking external endpoint uptime SLIs and historical SLA percentages.

- **[Gatus](https://github.com)**  
  Developer-oriented open-source health dashboard monitoring APIs and endpoints via YAML assertions with built-in uptime SLA/SLI tracking.

- **[LitmusChaos](https://github.com)**  
  CNCF graduated open-source chaos engineering framework for Kubernetes enabling SREs to inject faults and validate whether SLOs and error budgets hold under failure.

- **[Chaos Mesh](https://github.com)**  
  Cloud-native open-source chaos engineering platform for Kubernetes simulating network latency, pod failures, and I/O faults to test SLO resilience.

- **[Backstage (with Soundcheck / SLO Plugins)](https://github.com)**  
  CNCF Internal Developer Portal framework hosting service ownership catalogs and SLO reliability scorecards per engineering team.

- **[Kiali](https://github.com)**  
  Open-source service mesh observability console for Istio displaying real-time traffic health, error rates, and latency SLIs across microservices.

### Additional Strong Open-Source Options

- **[VictoriaMetrics](https://github.com)** for fast, resource-efficient long-term storage and PromQL/MetricsQL evaluation of multi-quarter SLO compliance windows.
- **[Grafana k6](https://github.com)** for defining performance thresholds and latency SLO assertions directly inside automated load and synthetic test scripts.
- **[Prometheus Blackbox Exporter](https://github.com)** for synthetic HTTP/HTTPS/DNS/TCP availability probing feeding directly into Sloth or Pyrra SLOs.
- **[OpenTelemetry Collector](https://github.com)** for vendor-neutral RED (Rate, Errors, Duration) metric generation feeding standardized SLIs.
- **[Statusnook / Kener](https://github.com)** for lightweight, modern open-source status pages communicating real-time service reliability and incident timelines to users.

**Frameworks for building custom systems**: Combine **Prometheus + VictoriaMetrics** (SLI metric collection & long-term retention), **Sloth** or **Pyrra + OpenSLO** (SLO-as-Code & multi-window burn-rate alerts), **Argo Rollouts** (SLO-gated canary deployments), **LitmusChaos** (resilience verification), and **Grafana + Dispatch + Grafana OnCall** (error budget dashboards & incident response) for a complete open-source SLO & Reliability Management stack.

## How to Contribute

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful!

## Disclaimer
