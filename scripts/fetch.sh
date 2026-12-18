#!/bin/sh
# Download CDC ILINet (outpatient influenza-like illness) from CDC FluView's own
# download service: national and the ten HHS regions, every season since 1997-98.
set -e
cd "$(dirname "$0")/.."
python3 - <<'PY'
import io, json, urllib.request, zipfile
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
base = "https://gis.cdc.gov/flu2"
req = urllib.request.Request(f"{base}/GetPhase02InitApp?appVersion=Public", headers={"User-Agent": UA})
init = json.load(urllib.request.urlopen(req, timeout=120))
seasons = [{"ID": s["seasonid"], "Name": str(s["seasonid"])} for s in init["seasons"]]
for name, rt, subs in [("national", 3, [{"ID": 0, "Name": ""}]), ("hhs-regions", 1, [{"ID": i, "Name": str(i)} for i in range(1, 11)])]:
    body = json.dumps({"AppVersion": "Public", "DatasourceDT": [{"ID": 1, "Name": "ILINet"}], "RegionTypeId": rt,
                       "SubRegionsDT": subs, "SeasonsDT": seasons}).encode()
    req = urllib.request.Request(f"{base}/PostPhase02DataDownload", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=300).read()))
    open(f"archive/ilinet-{name}.csv", "wb").write(z.read("ILINet.csv"))
    print(name, len(z.read("ILINet.csv").splitlines()))
PY
