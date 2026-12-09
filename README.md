# Awesome-SLO-Reliability-Management 🎯

<p align="center">
  <img src="assets/banner.svg" alt="Awesome SLO Reliability Management Banner" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>
  <a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>
  <img src="https://img.shields.io/github/stars/ishandutta2007/Awesome-SLO-Reliability-Management?style=flat-square&color=yellow" alt="Stars"/>
  <img src="https://img.shields.io/github/forks/ishandutta2007/Awesome-SLO-Reliability-Management?style=flat-square&color=blue" alt="Forks"/>
  <img src="https://img.shields.io/github/issues/ishandutta2007/Awesome-SLO-Reliability-Management?style=flat-square&color=red" alt="Issues"/>
  <img src="https://img.shields.io/github/license/ishandutta2007/Awesome-SLO-Reliability-Management?style=flat-square&color=green" alt="License"/>
  <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow&style=flat-square" /></a>
</p>

---

## 📊 Sector Overview & Market Dynamics

The **SLO & Reliability Management** market is estimated at **$8-12B** (2024) and growing at **25-30% CAGR**, driven by cloud-native adoption, SRE maturation, and increasing cost of downtime. The sector is **moderately concentrated** — the top 5 observability platforms (Datadog, Dynatrace, New Relic, Grafana, Honeycomb) capture ~60% of enterprise spend, while dedicated SLO pure-plays (Nobl9, Blameless) and incident management tools (incident.io, Rootly) carve out high-margin niches. No single "winner-take-all" dynamic exists; buyers typically compose best-of-breed stacks across observability, SLO-as-Code, and incident response.

**Pricing transparency note**: Only **Rootly** publishes transparent per-user pricing ($20/user/mo). Most vendors (Nobl9, Blameless, incident.io) use custom/quote-based pricing. Dynatrace, Datadog, New Relic, Honeycomb include SLOs as features within broader observability platforms. **Grafana Cloud** and **Google Cloud** offer the most generous free tiers with SLO functionality included. Public companies (Dynatrace, Datadog, New Relic) report ARR >$1B; private companies valued $150M-$6B.

---

## 🏢 SaaS/Hosted Platforms

*Sorted by Company Size (ARR) — descending*

| Product | Starting Price | Free Tier | Company Size | Valuation | Description |
|---------|----------------|-----------|--------------|-----------|-------------|
| **Google Cloud Service Monitoring** | SLOs free; pay for metrics/logs ingestion ($0.50/million API calls + $0.01/GB logs) | Free tier: 150 MB metrics/month, 100 MB logs/month, 1M API calls/month, 30-day retention forever | $41.2B ARR (Google Cloud) | $2T+ market cap (Alphabet) | Managed Google Cloud SRE tooling for defining availability and latency SLOs across GKE, Cloud Run, App Engine, and Istio service meshes. SLO feature is free; pay for underlying ingestion. |
| **Datadog** | Included in Pro/Enterprise plans; Pro starts at $15/host/mo (infra) or $31/host/mo (APM) — SLOs included at no extra cost | 14-day free trial; no permanent free tier for SLOs | $2.39B ARR | $45B market cap | Integrated SLO tracking and error budget alerting built atop Datadog monitors, APM traces, logs, and synthetic checks with executive reliability reporting. |
| **Dynatrace** | Included in platform (usage-based per host/volume); no standalone SLO pricing published | 15-day free trial of full platform; no permanent free tier | $1.58B ARR | $12B market cap | AI-powered SLO management built into Dynatrace combining real-time SLI evaluation, error budget burn-rate alerting, and Davis AI automated root-cause analysis. |
| **New Relic** | Included in platform (usage-based); 100 GB/month free ingestion then pay-as-you-go | Free tier: 100 GB/month free forever, 1 full-platform user, unlimited basic users | $1.04B ARR | $8B market cap | Full-stack observability SLO suite automating SLI baseline recommendations, compliance dashboards, and burn-rate alerts across microservices. |
| **Grafana Cloud** | Included in all tiers; Pro starts at $29/user/mo (billed annually) | Free forever: 3 users, 50 GB logs/metrics/traces, 500k Prometheus series, 14-day retention | $200M+ ARR (est.) | $6B (2022 Series D) | Managed SLO-as-Code and UI-driven reliability tool generating Prometheus recording rules, multi-window burn-rate alerts, and Grafana SLO dashboards. |
| **Honeycomb** | Included in Pro/Enterprise; pay-as-you-go events pricing (~$162/mo for 20M events) | Free forever: 1 user, 20M events/month, 60-day retention | $100M+ ARR (est.) | $1.1B (2023 Series D) | High-cardinality observability and SLO platform featuring BubbleUp anomaly detection to instantly pinpoint which attributes are burning through an error budget. |
| **Nobl9** | Custom/quote-based (per-service/SLO with volume discounts); no public list pricing | Free sandbox/trial via request (limited SLOs, 1 user); no permanent free tier | $15-20M ARR (est.) | $400M (2022 Series B) | Dedicated enterprise Service Level Objective platform aggregating SLIs from 30+ observability tools to track error budgets, burn rates, and business reliability goals. |
| **incident.io** | Custom/quote-based; no public list pricing | 14-day free trial; no permanent free tier | $10-15M ARR (est.) | $300M (2022 Series B) | Modern Slack-native incident response and reliability platform automating incident triage, status pages, on-call rotations, and post-incident learning. |
| **Blameless** | Custom/quote-based; no public list pricing | 14-day free trial; no permanent free tier | $10-15M ARR (est.) | $160M (2021 Series B) | End-to-end SRE and incident management platform uniting SLO error budget policies, automated incident workflows, Slack war rooms, and blameless retrospectives. |
| **Rootly** | $20/user/month (Incident Response Essentials or On-Call Essentials); AI SRE & Enterprise custom | 14-day free trial; no permanent free tier | $12M ARR (est.) | $150M (2023 Series A) | Automated incident management and SRE reliability platform streamlining war-room orchestration, SLO-linked incident workflows, and automated postmortems. |

---

## 🛠️ Open-Source GitHub Projects

*Sorted by GitHub_Stars — descending*

| Repo | GitHub_Stars | Description | Badge |
|------|-------|-------------|-------|
| [uptime-kuma](https://github.com/louislam/uptime-kuma/stargazers) | 95,360 | Self-hosted open-source availability monitor and status page generator ideal for tracking external endpoint uptime SLIs and historical SLA percentages. | [![Stars](https://img.shields.io/github/stars/louislam/uptime-kuma?style=social&color=white)](https://github.com/louislam/uptime-kuma/stargazers) |
| [grafana](https://github.com/grafana/grafana/stargazers) | 78,558 | Industry-standard open-source visualization platform providing rich SLO error-budget gauges, burn-rate charts, and multi-source reliability dashboards. | [![Stars](https://img.shields.io/github/stars/grafana/grafana?style=social&color=white)](https://github.com/grafana/grafana/stargazers) |
| [prometheus](https://github.com/prometheus/prometheus/stargazers) | 68,453 | CNCF graduated time-series monitoring engine forming the foundational metric and recording-rule backend for open-source SLI/SLO evaluation. | [![Stars](https://img.shields.io/github/stars/prometheus/prometheus?style=social&color=white)](https://github.com/prometheus/prometheus/stargazers) |
| [backstage](https://github.com/backstage/backstage/stargazers) | 35,002 | CNCF Internal Developer Portal framework hosting service ownership catalogs and SLO reliability scorecards per engineering team. | [![Stars](https://img.shields.io/github/stars/backstage/backstage?style=social&color=white)](https://github.com/backstage/backstage/stargazers) |
| [k6](https://github.com/grafana/k6/stargazers) | 32,505 | Define performance thresholds and latency SLO assertions directly inside automated load and synthetic test scripts. | [![Stars](https://img.shields.io/github/stars/grafana/k6?style=social&color=white)](https://github.com/grafana/k6/stargazers) |
| [victoriametrics](https://github.com/victoriametrics/victoriametrics/stargazers) | 18,395 | Fast, resource-efficient long-term storage and PromQL/MetricsQL evaluation of multi-quarter SLO compliance windows. | [![Stars](https://img.shields.io/github/stars/victoriametrics/victoriametrics?style=social&color=white)](https://github.com/victoriametrics/victoriametrics/stargazers) |
| [gatus](https://github.com/TwiN/gatus/stargazers) | 13,080 | Developer-oriented open-source health dashboard monitoring APIs and endpoints via YAML assertions with built-in uptime SLA/SLI tracking. | [![Stars](https://img.shields.io/github/stars/TwiN/gatus?style=social&color=white)](https://github.com/TwiN/gatus/stargazers) |
| [keep](https://github.com/keephq/keep/stargazers) | 12,593 | Open-source alert management and AIOps platform acting as a central reliability hub to deduplicate, correlate, and automate SLO burn-rate alerts. | [![Stars](https://img.shields.io/github/stars/keephq/keep?style=social&color=white)](https://github.com/keephq/keep/stargazers) |
| [coroot](https://github.com/coroot/coroot/stargazers) | 8,050 | Open-source eBPF-powered observability and APM platform with built-in availability and latency SLO tracking, automated root-cause analysis, and deployment correlation. | [![Stars](https://img.shields.io/github/stars/coroot/coroot?style=social&color=white)](https://github.com/coroot/coroot/stargazers) |
| [chaos-mesh](https://github.com/chaos-mesh/chaos-mesh/stargazers) | 8,012 | Cloud-native open-source chaos engineering platform for Kubernetes simulating network latency, pod failures, and I/O faults to test SLO resilience. | [![Stars](https://img.shields.io/github/stars/chaos-mesh/chaos-mesh?style=social&color=white)](https://github.com/chaos-mesh/chaos-mesh/stargazers) |
| [oneuptime](https://github.com/oneuptime/oneuptime/stargazers) | 7,884 | Complete open-source reliability platform uniting uptime/SLI probing, public status pages, incident management, on-call rotations, and telemetry. | [![Stars](https://img.shields.io/github/stars/oneuptime/oneuptime?style=social&color=white)](https://github.com/oneuptime/oneuptime/stargazers) |
| [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector/stargazers) | 7,855 | Vendor-neutral RED (Rate, Errors, Duration) metric generation feeding standardized SLIs. | [![Stars](https://img.shields.io/github/stars/open-telemetry/opentelemetry-collector?style=social&color=white)](https://github.com/open-telemetry/opentelemetry-collector/stargazers) |
| [netflix-dispatch](https://github.com/netflix/dispatch/stargazers) | 6,474 | Open-source crisis and incident management orchestration framework automating Slack war rooms, postmortem docs, and tickets. | [![Stars](https://img.shields.io/github/stars/netflix/dispatch?style=social&color=white)](https://github.com/netflix/dispatch/stargazers) |
| [blackbox-exporter](https://github.com/prometheus/blackbox_exporter/stargazers) | 5,987 | Synthetic HTTP/HTTPS/DNS/TCP availability probing feeding directly into Sloth or Pyrra SLOs. | [![Stars](https://img.shields.io/github/stars/prometheus/blackbox_exporter?style=social&color=white)](https://github.com/prometheus/blackbox_exporter/stargazers) |
| [litmuschaos](https://github.com/litmuschaos/litmus/stargazers) | 5,754 | CNCF graduated open-source chaos engineering framework for Kubernetes enabling SREs to inject faults and validate whether SLOs and error budgets hold under failure. | [![Stars](https://img.shields.io/github/stars/litmuschaos/litmus?style=social&color=white)](https://github.com/litmuschaos/litmus/stargazers) |
| [flagger](https://github.com/fluxcd/flagger/stargazers) | 5,443 | CNCF progressive delivery operator for Kubernetes that automates canary and blue/green rollouts gated by real-time Prometheus/OpenTelemetry SLI/SLO metrics. | [![Stars](https://img.shields.io/github/stars/fluxcd/flagger?style=social&color=white)](https://github.com/fluxcd/flagger/stargazers) |
| [grafana-oncall](https://github.com/grafana/oncall/stargazers) | 3,874 | Developer-friendly open-source incident response and on-call management tool routing SLO burn-rate alerts to Slack, Teams, SMS, and phone escalations. | [![Stars](https://img.shields.io/github/stars/grafana/oncall?style=social&color=white)](https://github.com/grafana/oncall/stargazers) |
| [kiali](https://github.com/kiali/kiali/stargazers) | 3,652 | Open-source service mesh observability console for Istio displaying real-time traffic health, error rates, and latency SLIs across microservices. | [![Stars](https://img.shields.io/github/stars/kiali/kiali?style=social&color=white)](https://github.com/kiali/kiali/stargazers) |
| [argo-rollouts](https://github.com/argoproj/argo-rollouts/stargazers) | 3,641 | CNCF Kubernetes controller enabling automated canary analysis and instant rollbacks whenever error-rate or latency SLIs breach defined thresholds. | [![Stars](https://img.shields.io/github/stars/argoproj/argo-rollouts?style=social&color=white)](https://github.com/argoproj/argo-rollouts/stargazers) |
| [keptn](https://github.com/keptn/keptn/stargazers) | 1,767 | CNCF open-source cloud-native application lifecycle and SLO orchestration framework automating pre-deployment and post-deployment SLI/SLO quality gates on Kubernetes. | [![Stars](https://img.shields.io/github/stars/keptn/keptn?style=social&color=white)](https://github.com/keptn/keptn/stargazers) |
| [pyrra](https://github.com/pyrra-dev/pyrra/stargazers) | 1,579 | Open-source tool and Kubernetes CRD/UI making SLOs with Prometheus simple, manageable, and accessible with automatic burn-rate alerts and error budget visualizations. | [![Stars](https://img.shields.io/github/stars/pyrra-dev/pyrra?style=social&color=white)](https://github.com/pyrra-dev/pyrra/stargazers) |
| [openslo](https://github.com/OpenSLO/OpenSLO/stargazers) | 1,552 | Vendor-neutral open-source specification and CLI validation toolkit standardizing SLO definitions as declarative YAML across observability backends. | [![Stars](https://img.shields.io/github/stars/OpenSLO/OpenSLO?style=social&color=white)](https://github.com/OpenSLO/OpenSLO/stargazers) |
| [oslo](https://github.com/OpenSLO/oslo/stargazers) | 222 | OpenSLO reference implementation and operator for Kubernetes. | [![Stars](https://img.shields.io/github/stars/OpenSLO/oslo?style=social&color=white)](https://github.com/OpenSLO/oslo/stargazers) |
| [sloth](https://github.com/sloth/sloth/stargazers) | 20 | Easy-to-use, production-ready open-source Prometheus SLO generator that compiles simple YAML specs into Google SRE multi-window, multi-burn-rate recording and alert rules. | [![Stars](https://img.shields.io/github/stars/sloth/sloth?style=social&color=white)](https://github.com/sloth/sloth/stargazers) |

---

### 🧱 Additional Strong Open-Source Options

- **[VictoriaMetrics](https://github.com/victoriametrics/victoriametrics)** for fast, resource-efficient long-term storage and PromQL/MetricsQL evaluation of multi-quarter SLO compliance windows.
- **[Grafana k6](https://github.com/grafana/k6)** for defining performance thresholds and latency SLO assertions directly inside automated load and synthetic test scripts.
- **[Prometheus Blackbox Exporter](https://github.com/prometheus/blackbox_exporter)** for synthetic HTTP/HTTPS/DNS/TCP availability probing feeding directly into Sloth or Pyrra SLOs.
- **[OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector)** for vendor-neutral RED (Rate, Errors, Duration) metric generation feeding standardized SLIs.
- **[Statusnook / Kener](https://github.com/statusnook/statusnook)** for lightweight, modern open-source status pages communicating real-time service reliability and incident timelines to users.

---

### 🏗️ Frameworks for Building Custom Systems

Combine **Prometheus + VictoriaMetrics** (SLI metric collection & long-term retention), **Sloth** or **Pyrra + OpenSLO** (SLO-as-Code & multi-window burn-rate alerts), **Argo Rollouts** (SLO-gated canary deployments), **LitmusChaos** (resilience verification), and **Grafana + Dispatch + Grafana OnCall** (error budget dashboards & incident response) for a complete open-source SLO & Reliability Management stack.

---

## 🤝 How to Contribute

1. **Fork** the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

⭐ **Star the repo if you find it useful!**

---

## 📜 Disclaimer

This list is curated for informational purposes only. Inclusion does not imply endorsement. Pricing and features may change; always verify with the vendor/project before making decisions.

---

## ⭐ Star History

[![Star History Chart](https://star-history.dera.page/svg?repos=ishandutta2007/Awesome-SLO-Reliability-Management&type=date&legend=top-left)](https://star-history.dera.page/#ishandutta2007/Awesome-SLO-Reliability-Management&type=date&legend=top-left)
[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-SLO-Reliability-Management&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-SLO-Reliability-Management&type=date&legend=top-left)

---

## 💖 Support

Thank you for checking out **Awesome-SLO-Reliability-Management**! 

If this curated list helped you discover great SLO & reliability tools, please consider:
- ⭐ **Starring** this repository
- 🍴 **Forking** and contributing your favorite tools
- 📢 **Sharing** with your SRE/platform engineering peers
- ☕ **Buying me a coffee** via [GitHub Sponsors](https://github.com/sponsors/ishandutta2007)

Your support keeps this list updated and growing! 🙏

---

<p align="center">
  <sub>Curated with ❤️ by <a href="https://github.com/ishandutta2007">ishandutta2007</a> | Last updated: December 2026</sub>
</p>
