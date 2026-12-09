import urllib.request
import json
import time

repos = [
    'sloth/sloth',
    'OpenSLO/OpenSLO',
    'OpenSLO/oslo',
    'pyrra-dev/pyrra',
    'prometheus/prometheus',
    'grafana/grafana',
    'coroot/coroot',
    'keptn/keptn',
    'fluxcd/flagger',
    'argoproj/argo-rollouts',
    'grafana/oncall',
    'target/goalert',
    'netflix/dispatch',
    'keephq/keep',
    'oneuptime/oneuptime',
    'uptime-kuma/uptime-kuma',
    'TwiN/gatus',
    'litmuschaos/litmus',
    'chaos-mesh/chaos-mesh',
    'backstage/backstage',
    'kiali/kiali',
    'victoriametrics/victoriametrics',
    'grafana/k6',
    'prometheus/blackbox_exporter',
    'open-telemetry/opentelemetry-collector',
]

for repo in repos:
    try:
        r = urllib.request.urlopen('https://api.github.com/repos/' + repo)
        d = json.load(r)
        print(repo + ': ' + str(d['stargazers_count']))
    except Exception as e:
        print(repo + ': ERROR - ' + str(e))
    time.sleep(0.5)