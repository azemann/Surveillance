#!/usr/bin/env sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$root"

required_files='README.md
AGENTS.md
VERSION
PROJECT_STATE.md
RETROSPECTIVE.md
docs/000_Vision.md
docs/001_Glossaire.md
docs/002_Principes.md
docs/003_Perimetre.md
docs/004_Sources_Et_Preuve.md
docs/005_Exigences.md
docs/008_Registre_Risques.md
docs/010_Cas_Usage.md
docs/020_Modele_Metier.md
docs/030_Architecture.md
docs/041_Registre_Technologique.md
docs/042_Cycle_Livraison_Universel.md
docs/045_Donnees_Et_Schemas.md
docs/060_Qualite_Et_Tests.md
docs/070_Securite_Et_Donnees.md
docs/075_Contrats_Et_Erreurs.md
docs/080_Exploitation.md
docs/095_Registre_Audit.md'

if [ "${TEMPLATE_MODE:-0}" = "1" ]; then
  required_files="$required_files
project.yaml
schemas/project.schema.json
profiles/technology/README.md"
  required_files="$required_files
docs/090_Decisions/ADR-0003-cycle-livraison-universel.md
profiles/delivery/README.md
profiles/delivery/orchestrators/github-actions.yaml
examples/project.delivery.yaml"
  required_files="$required_files
scripts/validate-manifest.py
scripts/requirements-validation.txt"
fi

failed=0
old_ifs=$IFS
IFS='
'
for path in $required_files; do
  if [ ! -f "$path" ]; then
    printf 'MANQUANT %s\n' "$path" >&2
    failed=1
  fi
done
IFS=$old_ifs

if [ "${TEMPLATE_MODE:-0}" != "1" ]; then
  placeholder_files=$(grep -RIl --exclude='ADR-0000-modele.md' --exclude='check-project.sh' '{{[A-Z0-9_][A-Z0-9_]*}}' . || true)
  if [ -n "$placeholder_files" ]; then
    printf 'VARIABLES NON REMPLACÉES\n%s\n' "$placeholder_files" >&2
    failed=1
  fi
fi

if grep -RInE --exclude-dir=.git --exclude='.env.example' '(api[_-]?key|token|password|secret)[[:space:]]*[:=][[:space:]]*[^<{[:space:]][^[:space:]]*' . >/dev/null 2>&1; then
  printf 'SECRET POTENTIEL DÉTECTÉ : vérifier manuellement.\n' >&2
  failed=1
fi

python3 - <<'PY' || failed=1
import json
from pathlib import Path

json.loads(Path('schemas/project.schema.json').read_text())
try:
    import yaml
except ImportError:
    raise SystemExit(0)

for path in Path('.').rglob('*.yaml'):
    yaml.safe_load(path.read_text())
PY

if [ "$failed" -ne 0 ]; then
  exit 1
fi

printf 'Contrôle structurel réussi.\n'
