#!/usr/bin/env python3
"""Control previo a la publicación: detiene el pipeline si algo no cumple."""
import json, pathlib, plistlib, re, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((raiz / "config/distribucion.json").read_text(encoding="utf-8"))
fallas = 0

def revisar(ok, texto):
    global fallas
    print(("[OK]    " if ok else "[FALLA] ") + texto)
    fallas += not ok

for app, c in cfg.items():
    base = raiz / "apps" / app
    gradle = (base / "android/build.gradle.kts").read_text(encoding="utf-8")
    manifest = (base / "android/AndroidManifest.xml").read_text(encoding="utf-8")
    info = plistlib.loads((base / "ios/Info.plist").read_bytes())
    sdk = int(re.search(r"targetSdk = (\d+)", gradle).group(1))
    print(f"--- {app} ---")
    revisar(sdk >= 36, f"targetSdk {sdk} (mínimo 36)")
    revisar("isMinifyEnabled = true" in gradle, "ofuscación con R8")
    revisar('usesCleartextTraffic="false"' in manifest, "tráfico sin cifrar bloqueado")
    revisar("android.permission.ACCESS_BACKGROUND_LOCATION" not in manifest,
            "sin permiso de ubicación en segundo plano")
    revisar(info["CFBundleIdentifier"] == f"mx.logiruta.{app}", "identificador iOS")
    revisar("NSLocationWhenInUseUsageDescription" in info, "texto de permiso iOS")
    revisar((raiz / c["privacidad"]).exists(), "aviso de privacidad presente")

revisar("privado" in cfg["conductor"]["android"] and "privada" in cfg["conductor"]["ios"],
        "Conductor configurada como distribución privada")
print(f"\nResultado: {fallas} falla(s)")
sys.exit(1 if fallas else 0)
