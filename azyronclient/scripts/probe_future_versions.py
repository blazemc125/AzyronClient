#!/usr/bin/env python3
"""Read-only probe of Mojang/Fabric metadata; this does not certify client support."""
import json
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

TARGETS = ("26.2", "26.3")
USER_AGENT = "AZYRON-CLIENT-compatibility-probe/2.5.1 (github.com/blazemc125/AzyronClient)"
MOJANG_MANIFEST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
FABRIC_META = "https://meta.fabricmc.net/v2/versions"
FABRIC_API_METADATA = "https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/maven-metadata.xml"
TIMEOUT = 30


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return response.read()


def get_json(url):
    return json.loads(fetch(url).decode("utf-8"))


def safe_probe(url, parse):
    try:
        return parse(fetch(url)), None
    except Exception as exc:  # Metadata failures are recorded, never converted to support claims.
        return None, "%s: %s" % (type(exc).__name__, exc)


def main():
    manifest, manifest_error = safe_probe(MOJANG_MANIFEST, lambda raw: json.loads(raw.decode("utf-8")))
    versions = {item.get("id"): item for item in (manifest or {}).get("versions", [])}
    report = {
        "probe": "metadata only; not a compile or runtime compatibility test",
        "mojang_manifest_url": MOJANG_MANIFEST,
        "mojang_manifest_error": manifest_error,
        "targets": {},
    }

    for target in TARGETS:
        row = versions.get(target)
        result = {
            "official_version_listed": row is not None if manifest is not None else None,
            "official_type": row.get("type") if row else None,
            "official_release_time": row.get("releaseTime") if row else None,
            "yarn_mappings": [],
            "fabric_loader_versions": [],
            "fabric_api_versions": [],
            "probe_errors": {},
            "support_claim": False,
        }
        if manifest is None:
            result["probe_errors"]["mojang_manifest"] = manifest_error
        if row is not None:
            yarn, error = safe_probe(FABRIC_META + "/yarn/" + target, lambda raw: json.loads(raw.decode("utf-8")))
            if error:
                result["probe_errors"]["yarn"] = error
            else:
                result["yarn_mappings"] = [item.get("version") for item in yarn or [] if item.get("version")]

            loader, error = safe_probe(FABRIC_META + "/loader/" + target, lambda raw: json.loads(raw.decode("utf-8")))
            if error:
                result["probe_errors"]["fabric_loader"] = error
            else:
                result["fabric_loader_versions"] = [item.get("loader", {}).get("version") for item in loader or []
                                                     if item.get("loader", {}).get("version")]

            metadata, error = safe_probe(FABRIC_API_METADATA, lambda raw: ET.fromstring(raw))
            if error:
                result["probe_errors"]["fabric_api"] = error
            else:
                values = [node.text or "" for node in metadata.findall(".//version")]
                result["fabric_api_versions"] = [value for value in values if value.endswith("+" + target)]
        report["targets"][target] = result

    os.makedirs("build", exist_ok=True)
    output = "build/future-version-probe.json"
    with open(output, "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, sort_keys=True)
        handle.write("\n")

    print("Metadata-only probe; no 26.x support is asserted.")
    for target in TARGETS:
        info = report["targets"][target]
        summary_line = "MC %s: Mojang-listed=%s type=%s; Yarn=%d; Fabric Loader=%d; exact Fabric API=%d; support_claim=false" % (
            target,
            info["official_version_listed"],
            info["official_type"] or "n/a",
            len(info["yarn_mappings"]),
            len(info["fabric_loader_versions"]),
            len(info["fabric_api_versions"]),
        )
        print(summary_line)
        print("::notice::" + summary_line)
        for name, error in info["probe_errors"].items():
            print("  %s probe: %s" % (name, error))
    print("Full machine-readable report: %s" % output)

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write("## Minecraft 26.x metadata probe\n\n")
            handle.write("Metadata availability only; successful build/runtime compatibility is **not** implied.\n\n")
            handle.write("| Target | Mojang list | type | Yarn mappings | Fabric Loader | Exact Fabric API | Support claim |\n")
            handle.write("|---|---:|---|---:|---:|---:|---|\n")
            for target in TARGETS:
                info = report["targets"][target]
                handle.write("| %s | %s | %s | %d | %d | %d | No |\n" % (
                    target, info["official_version_listed"], info["official_type"] or "n/a",
                    len(info["yarn_mappings"]), len(info["fabric_loader_versions"]),
                    len(info["fabric_api_versions"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
