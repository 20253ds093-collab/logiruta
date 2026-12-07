# LogiRuta: configuración de empaquetado y distribución
Proyecto académico AVS.04.02.01. Contiene la configuración de publicación, no las apps completas.

| App | Android | iOS |
|---|---|---|
| Cliente | Google Play público | App Store público |
| Conductor | Managed Google Play privado | Custom App privada |

## Estructura
- `apps/` configuración nativa por app
- `fastlane/`, `.github/workflows/` automatización
- `scripts/` validación previa
- `config/`, `docs/` canales, privacidad, ficha y checklist

## Uso
    python3 scripts/validar_release.py

## Control de versiones
`main` (producción, protegida), `develop` (integración), `feature/*`, `hotfix/*`.
Versionado semántico; etiquetas `cliente-vX.Y.Z` y `conductor-vX.Y.Z`.
Las llaves y certificados se guardan en secretos de GitHub, nunca en el repositorio.
