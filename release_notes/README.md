# release_notes/

One folder per released version of this investigation hub.  Whether
this repo *deposits* a release at all is gated on the Phase 4 stance
decision (see [`CLAUDE.md`](../CLAUDE.md) `CURRENT STATUS`); if
Phase 4 decides not to deposit, the artefacts below are never
produced and this README is documentation-only.

Per-release artefacts, by directory:

`release_notes/`:

- `vX.Y.md` -- **change log** for the release.  Long-form, internal:
  what changed, why, what's deferred, bibliography additions,
  reproducibility instructions.
- `vX.Y-release-message.md` -- **GitHub Release body**.  Outward-
  facing headline + audit-status delta; posted alongside the tag.
- `vX.Y-zenodo-description.txt` -- text pasted into Zenodo's
  **Description** field at deposit time.  Plain text; format
  modelled on
  `C:\dev\dcl-sm-derivation\release_notes\zenodo_description.txt`.
- `zenodo_references.txt` -- text pasted into Zenodo's
  **References** field (bibliographic citations, one per line).
  Durable: reuse and edit each release.
- `zenodo_related_works.txt` -- entries for Zenodo's
  **Related / alternate identifiers** section.  Durable: reuse
  and edit each release.

`.vscode/` (produced by step 9; ensure tracked):

- `extensions.txt` -- `code --list-extensions --show-versions`
  snapshot, one `extension-id@version` per line.

`.dev-shell/` (produced by step 10; ensure tracked):

- `Dockerfile` -- reproducible container image spec.  Default
  base `python:3.12-slim` (overridable via
  `--build-arg PYTHON_VERSION=...`).
- `requirements.txt` -- `pip freeze` snapshot of the active
  venv at release time.  Distinct from `virtual-env-requirements.txt`
  (loose pins for everyday dev); this file captures the exact
  resolved versions for reproducibility.

Repo root (produced by step 10):

- `HOWTO_REPRODUCE.md` -- copied from wcde's templates by
  `generate-dockerfile`.  Reviewer-facing reproduction guide.

Markdown templates:

- `TEMPLATE.md` for the change log
- `TEMPLATE-release-message.md` for the Release body

## Pre-release: bump pinned `dcl_core` to a tagged release

This investigation depends on the shared `dcl_core` engine via a
git URL in `virtual-env-requirements.txt`.  **Before the release
flow below, the pin MUST point at a `@vX.Y.Z` tag, not `@main`.**
A deposit pinned to `@main` is non-reproducible: a reviewer cloning
the tag in two years would get whatever `dcl_core`'s `main` is at
that point, not the engine version the deposit was actually run
against.

Workflow:

1. **Confirm `dcl-core` has a tagged release** at the version this
   deposit will pin.  If not, cut one in the `dcl-core` repo first
   (see `dcl-core/release_notes/README.md`), then come back here.
   Phase 2 numerics on the `core` half of the 4-cell grid block
   on `dcl-core` v0.2.0 (the release that adds `prob_floor`); do
   not deposit before that release exists.

2. **Update `virtual-env-requirements.txt`:** replace the existing
   pin with the tagged version, e.g.

   ```text
   dcl_core @ git+https://github.com/JackDMenendez/dcl-core@v0.2.0
   ```

3. **Add a `references:` entry to `CITATION.cff`** citing the
   `dcl_core` release's Zenodo DOI:

   ```yaml
   references:
     - type: software
       title: "dcl_core: Core library for the A=1 Discrete Causal Lattice framework"
       authors:
         - family-names: Menendez
           given-names: Jack
       version: vX.Y.Z
       doi: 10.5281/zenodo.XXXXXXXX
       year: 2026
       notes: "Engine release this investigation's experiments ran against; pinned in virtual-env-requirements.txt to this exact tag."
   ```

4. **Reinstall the venv** to pick up the pinned version:

   ```bash
   ./refresh-deps.sh   # (or refresh-deps.cmd from Windows CMD)
   ```

   The helper handles PEP 668 on MSYS2 and surgically force-
   reinstalls only `dcl_core`.

5. **Re-run the 4-cell-grid experiments end-to-end** as a quick
   check that nothing broke under the pin change.

6. **Commit "Pre-release: pin dcl_core to vX.Y.Z"** as this
   investigation's pre-release checkpoint before continuing.

Do this even if you believe the engine has not changed; the
discipline of pin-then-rerun is what guarantees the deposit's
reproducibility.

## Release flow (v2 -- 2026-05-26)

This protocol applies uniformly to every subproject in the
A=1 Discrete Causal Lattice series (dcl-core, dcl-delta-p-min,
dcl-paper-03, future ones).  Each step is owned by either
**Claude** (the agent running inside this repo) or **User**;
do not skip an owner-marked step.  Steps marked **conditional**
apply only if the named artefact exists in this repo
(e.g. step 8 applies only if `paper/main.tex` is present).

| # | Step | Owner |
|---|---|---|
| 1 | CI green on `main`. | Claude |
| 2 | Bump `src/<pkg>/_version.py` (if a package exists) and `CITATION.cff` (`version`, `date-released`). | Claude |
| 3 | Draft `release_notes/vX.Y.md` and `release_notes/vX.Y-release-message.md`. | Claude |
| 4 | Draft `release_notes/vX.Y-zenodo-description.txt` (model: `dcl-sm-derivation/release_notes/zenodo_description.txt`). | Claude |
| 5 | Draft or update `release_notes/zenodo_references.txt`. | Claude |
| 6 | Draft or update `release_notes/zenodo_related_works.txt`. | Claude |
| 7 | Run unit tests (`pytest tests -v`); CI matrix on `main` must also be green. | Claude |
| 8 | **Conditional (`paper/main.tex` exists):** | |
| 8a |   Add version to title in `main.tex`. | Claude |
| 8b |   Review abstract, introduction, conclusion, `References.bib`; make necessary changes. | Claude |
| 8c |   Build `main.tex` to `build/`. | Claude |
| 8d |   Review PDF in `build/`. | User |
| 9 | Run wcde's `export-vscode-extensions` (see *Helper scripts* below); writes `.vscode/extensions.txt`. | Claude |
| 10 | Run wcde's `generate-dockerfile`; writes `.dev-shell/Dockerfile`, `.dev-shell/requirements.txt`, and copies `HOWTO_REPRODUCE.md` to repo root. | Claude |
| 11 | Reserve a Zenodo DOI (Zenodo "New upload" -> *Reserve DOI*) and supply the DOI string to Claude. | User |
| 12 | DOI lands in `release_notes/vX.Y.md`. | Claude |
| 13 | DOI lands in `CITATION.cff` (`doi:` field). | Claude |
| 14 | **Conditional (`paper/main.tex` exists):** | |
| 14a |   DOI lands in `main.tex` (`\thanks{}` block). | Claude |
| 14b |   Rebuild PDF (`./build.sh paper`). | Claude |
| 14c |   Final document check. | User |
| 14d |   Rename PDF to `stage/<doc-title>-vX.Y.pdf` (durable per-version snapshot). | User |
| 14e |   Upload the snapshotted PDF to Zenodo. | User |
| 15 | Upload software files (data products, source archive, etc.) to Zenodo. | User |
| 16 | Commit generated files + version bump (DOI included). | Claude |
| 17 | Tag `vX.Y` and push the tag.  (Tags are immutable once pushed; Claude must surface what it is about to do before running this.) | Claude |
| 18 | Create the GitHub Release draft using the `vX.Y-release-message.md` body. | User |
| 19 | (Optional) Publish to PyPI -- **skip by default**; opt-in only when explicitly requested. | User |
| 20 | Publish the GitHub Release (click *Publish* in the GitHub UI). | User |
| 21 | Supply Claude with the project-plan delta needed for the release. | User |
| 22 | Update project plan with release info. | Claude |
| 23 | Update GitHub project board. | User |

## Helper scripts provided by wcde

Steps 9 and 10 invoke scripts that live in [wcde](../../wcde/)
(the user's reproducible Windows dev-environment repo, default
location `C:\dev\wcde`).  These scripts are NOT on PATH;
invoke them by their full path, with the target repo as the
trailing argument (defaults to `.` if omitted):

| Step | POSIX (bash, MSYS2/UCRT64) | Windows (cmd) |
|---|---|---|
| 9 | `bash /c/dev/wcde/shells/bash/lib/export-vscode-extensions.sh .` | `C:\dev\wcde\shells\windows\lib\export-vscode-extensions.cmd .` |
| 10 | `bash /c/dev/wcde/shells/bash/lib/generate-dockerfile.sh .` | `C:\dev\wcde\shells\windows\lib\generate-dockerfile.cmd .` |

Both scripts are idempotent -- safe to re-run.  If wcde lives
elsewhere on a contributor's machine, substitute the actual path.

**Caveats to address per release:**

- `generate-dockerfile`'s output Dockerfile pins `python:3.12-slim`
  by default.  The user's actual dev Python is 3.14.5 -- pass
  `--build-arg PYTHON_VERSION=3.14` when building the image, or
  edit the `ARG PYTHON_VERSION` line in the generated Dockerfile
  before committing.
- `.vscode/` is otherwise blanket-ignored in this repo; the
  `.vscode/*` + `!.vscode/extensions.txt` pattern in `.gitignore`
  keeps the snapshot tracked so PR contributors can rebuild the
  same VS Code workspace.  Do not collapse the `.vscode/*` rule
  back to `.vscode/`.
- `.dev-shell/` is wcde-specific; confirm it is tracked before
  committing in step 16.

## Immutability

Once a tag is pushed and the GitHub Release is published, **the
released version is immutable**.  Do not amend the tagged commit.
Do not re-deposit on Zenodo.  A typo in the release notes gets a
follow-up PATCH release; do not rewrite history.
