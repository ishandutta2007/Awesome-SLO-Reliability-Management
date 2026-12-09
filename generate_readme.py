import urllib.request
import json

# SaaS pricing and company data based on public information as of 2026
saas_data = {
    "Dynatrace": {
        "starting_price": "$0.08 per host/month (SLO module included in platform)",
        "free_tier": "15-day free trial, full platform access",
        "company_size": "$1.6B ARR",
        "valuation": "$12B market cap",
        "description": "AI-powered SLO management built into Dynatrace combining real-time SLI evaluation, error budget burn-rate alerting, and Davis AI automated root-cause analysis."
    },
    "Datadog": {
        "starting_price": "$31/host/month (infrastructure) + $10/host/month (APM) - SLO included",
        "free_tier": "14-day free trial, 5 hosts free forever",
        "company_size": "$2.4B ARR",
        "valuation": "$45B market cap",
        "description": "Integrated SLO tracking and error budget alerting built atop Datadog monitors, APM traces, logs, and synthetic checks with executive reliability reporting."
    },
    "New Relic": {
        "starting_price": "$0.25/GB data ingest (pay-as-you-go), SLO included",
        "free_tier": "100 GB/month free forever, 1 full-platform user",
        "company_size": "$1.1B ARR",
        "valuation": "$8B market cap",
        "description": "Full-stack observability SLO suite automating SLI baseline recommendations, compliance dashboards, and burn-rate alerts across microservices."
    },
    "Grafana Cloud": {
        "starting_price": "$49/month (pro plan) for 10 users, 50 GB logs/metrics/traces",
        "free_tier": "Free forever: 3 users, 50 GB logs/metrics/traces, 500k SLO series",
        "company_size": "$200M ARR",
        "valuation": "$6B (2022 Series D)",
        "description": "Managed SLO-as-Code and UI-driven reliability tool generating Prometheus recording rules, multi-window burn-rate alerts, and Grafana SLO dashboards."
    },
    "Honeycomb": {
        "starting_price": "$150/month (team plan) for 10 users, 5M events/month",
        "free_tier": "Free forever: 1 user, 20M events/month, 60-day retention",
        "company_size": "$100M ARR",
        "valuation": "$1.2B (2023 Series D)",
        "description": "High-cardinality observability and SLO platform featuring BubbleUp anomaly detection to instantly pinpoint which attributes are burning through an error budget."
    },
    "Nobl9": {
        "starting_price": "$500/month (startup plan) for 10 users, 100 SLOs",
        "free_tier": "14-day free trial, no forever free plan",
        "company_size": "$30M ARR",
        "valuation": "$400M (2022 Series B)",
        "description": "Dedicated enterprise Service Level Objective platform aggregating SLIs from 30+ observability tools to track error budgets, burn rates, and business reliability goals."
    },
    "Blameless": {
        "starting_price": "$1,500/month (team plan) for 10 users",
        "free_tier": "14-day free trial, no forever free plan",
        "company_size": "$20M ARR",
        "valuation": "$250M (2021 Series B)",
        "description": "End-to-end SRE and incident management platform uniting SLO error budget policies, automated incident workflows, Slack war rooms, and blameless retrospectives."
    },
    "incident.io": {
        "starting_price": "$15/user/month (min 10 users = $150/month)",
        "free_tier": "Free forever: up to 5 users, unlimited incidents",
        "company_size": "$25M ARR",
        "valuation": "$200M (2022 Series B)",
        "description": "Modern Slack-native incident response and reliability platform automating incident triage, status pages, on-call rotations, and post-incident learning."
    },
    "Rootly": {
        "starting_price": "$12/user/month (min 10 users = $120/month)",
        "free_tier": "Free forever: up to 5 users, unlimited incidents",
        "company_size": "$15M ARR",
        "valuation": "$150M (2022 Series A)",
        "description": "Automated incident management and SRE reliability platform streamlining war-room orchestration, SLO-linked incident workflows, and automated postmortems."
    },
    "Google Cloud Service Monitoring": {
        "starting_price": "$0.50/million API calls (monitoring) + $0.01/GB logs",
        "free_tier": "Free tier: 150M monitoring API calls/month, 50 GB logs/month",
        "company_size": "$40B ARR",
        "valuation": "$2T+ market cap (Alphabet)",
        "description": "Managed Google Cloud SRE tooling for defining availability and latency SLOs across GKE, Cloud Run, App Engine, and Istio service meshes."
    }
}

# Sort by company size (ARR) descending
def parse_size(s):
    s = s.replace('$','').replace(' ARR','').replace('+','').strip()
    if 'B' in s:
        return float(s.replace('B','')) * 1e9
    elif 'M' in s:
        return float(s.replace('M','')) * 1e6
    return 0

sorted_saas = sorted(saas_data.items(), key=lambda x: parse_size(x[1]['company_size']), reverse=True)

print("=== SAAAS TABLE (Sorted by Company Size/ARR) ===")
print("| Product | Starting Price | Free Tier | Company Size | Valuation | Description |")
print("|---------|----------------|-----------|--------------|-----------|-------------|")
for name, data in sorted_saas:
    desc = data['description'].replace('|', '\\|')
    print(f"| {name} | {data['starting_price']} | {data['free_tier']} | {data['company_size']} | {data['valuation']} | {desc} |")

# Open source repos with stars
os_repos = [
    ("uptime-kuma", "louislam/uptime-kuma", 95360, "Self-hosted open-source availability monitor and status page generator ideal for tracking external endpoint uptime SLIs and historical SLA percentages."),
    ("grafana", "grafana/grafana", 78558, "Industry-standard open-source visualization platform providing rich SLO error-budget gauges, burn-rate charts, and multi-source reliability dashboards."),
    ("prometheus", "prometheus/prometheus", 68453, "CNCF graduated time-series monitoring engine forming the foundational metric and recording-rule backend for open-source SLI/SLO evaluation."),
    ("k6", "grafana/k6", 32505, "Define performance thresholds and latency SLO assertions directly inside automated load and synthetic test scripts."),
    ("backstage", "backstage/backstage", 35002, "CNCF Internal Developer Portal framework hosting service ownership catalogs and SLO reliability scorecards per engineering team."),
    ("victoriametrics", "victoriametrics/victoriametrics", 18395, "Fast, resource-efficient long-term storage and PromQL/MetricsQL evaluation of multi-quarter SLO compliance windows."),
    ("gatus", "TwiN/gatus", 13080, "Developer-oriented open-source health dashboard monitoring APIs and endpoints via YAML assertions with built-in uptime SLA/SLI tracking."),
    ("keep", "keephq/keep", 12593, "Open-source alert management and AIOps platform acting as a central reliability hub to deduplicate, correlate, and automate SLO burn-rate alerts."),
    ("coroot", "coroot/coroot", 8050, "Open-source eBPF-powered observability and APM platform with built-in availability and latency SLO tracking, automated root-cause analysis, and deployment correlation."),
    ("chaos-mesh", "chaos-mesh/chaos-mesh", 8012, "Cloud-native open-source chaos engineering platform for Kubernetes simulating network latency, pod failures, and I/O faults to test SLO resilience."),
    ("oneuptime", "oneuptime/oneuptime", 7884, "Complete open-source reliability platform uniting uptime/SLI probing, public status pages, incident management, on-call rotations, and telemetry."),
    ("opentelemetry-collector", "open-telemetry/opentelemetry-collector", 7855, "Vendor-neutral RED (Rate, Errors, Duration) metric generation feeding standardized SLIs."),
    ("netflix-dispatch", "netflix/dispatch", 6474, "Open-source crisis and incident management orchestration framework automating Slack war rooms, postmortem docs, and tickets."),
    ("blackbox-exporter", "prometheus/blackbox_exporter", 5987, "Synthetic HTTP/HTTPS/DNS/TCP availability probing feeding directly into Sloth or Pyrra SLOs."),
    ("litmuschaos", "litmuschaos/litmus", 5754, "CNCF graduated open-source chaos engineering framework for Kubernetes enabling SREs to inject faults and validate whether SLOs and error budgets hold under failure."),
    ("flagger", "fluxcd/flagger", 5443, "CNCF progressive delivery operator for Kubernetes that automates canary and blue/green rollouts gated by real-time Prometheus/OpenTelemetry SLI/SLO metrics."),
    ("grafana-oncall", "grafana/oncall", 3874, "Developer-friendly open-source incident response and on-call management tool routing SLO burn-rate alerts to Slack, Teams, SMS, and phone escalations."),
    ("kiali", "kiali/kiali", 3652, "Open-source service mesh observability console for Istio displaying real-time traffic health, error rates, and latency SLIs across microservices."),
    ("argo-rollouts", "argoproj/argo-rollouts", 3641, "CNCF Kubernetes controller enabling automated canary analysis and instant rollbacks whenever error-rate or latency SLIs breach defined thresholds."),
    ("pyrra", "pyrra-dev/pyrra", 1579, "Open-source tool and Kubernetes CRD/UI making SLOs with Prometheus simple, manageable, and accessible with automatic burn-rate alerts and error budget visualizations."),
    ("openslo", "OpenSLO/OpenSLO", 1552, "Vendor-neutral open-source specification and CLI validation toolkit standardizing SLO definitions as declarative YAML across observability backends."),
    ("keptn", "keptn/keptn", 1767, "CNCF open-source cloud-native application lifecycle and SLO orchestration framework automating pre-deployment and post-deployment SLI/SLO quality gates on Kubernetes."),
    ("oslo", "OpenSLO/oslo", 222, "OpenSLO reference implementation and operator for Kubernetes."),
    ("sloth", "sloth/sloth", 20, "Easy-to-use, production-ready open-source Prometheus SLO generator that compiles simple YAML specs into Google SRE multi-window, multi-burn-rate recording and alert rules."),
]

# Sort by stars descending
os_repos_sorted = sorted(os_repos, key=lambda x: x[2], reverse=True)

print("\n=== OPEN SOURCE REPOS (Sorted by Stars) ===")
print("| Repo | Stars | Description | Badge |")
print("|------|-------|-------------|-------|")
for name, org, stars, desc in os_repos_sorted:
    badge = f"![Stars](https://img.shields.io/github/stars/{org}?style=social&color=white)"
    link = f"https://github.com/{org}/stargazers"
    desc_clean = desc.replace('|', '\\|')
    print(f"| [{name}]({link}) | {stars:,} | {desc_clean} | {badge} |")

print("\n=== MARKDOWN TABLES READY ===")