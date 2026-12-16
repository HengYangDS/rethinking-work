package ci

import "list"

// The installed common model (ETHOS `.config/ci/verification.cue`) generates the verification
// job of the declared Forge from `verification.toml`, and `ethos lane project` writes the native
// file. This file adds what the model leaves to the repository: a macOS job that builds the PDF
// and the practice archive and keeps them as artifacts. It takes its supply, rules, time limit and
// artifact lifetime from the verification job of the same Forge, runner and trust, so a change to
// the model or to `verification.toml` reaches it unchanged.

// The build's outputs (publication/justfile, `pdf` and `archive`) are the only files of their folders
// in a fresh checkout; a tag event builds that tag's edition, since a full checkout carries the tags.
outputs: [
	{label: "PDF", path: "build/artifacts/pdf/*.pdf"},
	{label: "Edition archive", path: "build/artifacts/edition/*.tgz"},
]
build: "mise exec --locked -- just --justfile publication/justfile ci-artifacts"

let verify = compiled.providers.github.jobs.verify

// The verification job's supply is every step before the one that prepares its evidence directory.
let evidenceStep = [for i, step in verify.steps if step.name != _|_ if step.name == "Prepare owned evidence directory" {i}][0]

// The publication job is the verification job on the first declared runner, with its own steps.
publicationJob: {
	for key, value in verify if key != "runs-on" && key != "strategy" && key != "steps" {(key): value}
	"runs-on": _inputs.ci.github.runners[0]
	steps: list.Concat([list.Slice(verify.steps, 0, evidenceStep), [{
		name: "Build the PDF and the edition archive"
		run:  build
	}], [for artifact in outputs {
		name: "Upload \(artifact.label) without re-archiving"
		uses: [for step in verify.steps if step.uses != _|_ if step.uses =~ "^actions/upload-artifact@" {step.uses}][0]
		with: {
			path:                artifact.path
			archive:             false
			"if-no-files-found": "error"
			"retention-days": [for step in verify.steps if step.with != _|_ if step.with["retention-days"] != _|_ {step.with["retention-days"]}][0]
		}
	}]])
}

compiled: providers: github: jobs: publication: publicationJob
