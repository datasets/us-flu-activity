#!/bin/sh
# Download CDC ILINet (outpatient influenza-like illness) from the Delphi Epidata
# API at Carnegie Mellon, which mirrors CDC FluView week by week: national and
# the ten HHS regions, every week since the 1997-98 season.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
end=$(date +%Y)53
for r in nat hhs1 hhs2 hhs3 hhs4 hhs5 hhs6 hhs7 hhs8 hhs9 hhs10; do
  curl -fsSL -A "$ua" "https://api.delphi.cmu.edu/epidata/fluview/?regions=$r&epiweeks=199740-$end" -o "archive/fluview-$r.json"
  python3 -c "import json,sys; d=json.load(open(sys.argv[1])); assert d['result']==1, d['message']; print(sys.argv[1], len(d['epidata']))" "archive/fluview-$r.json"
  sleep 1
done
