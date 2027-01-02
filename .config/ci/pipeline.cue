package ci

import "list"

// The installed common model (ETHOS `.config/ci/verification.cue`) generates the verification
// job of the declared Forge from `verification.toml`, and `ethos lane project` writes the native
// file. This file adds what the model leaves to the repository: a macOS job that builds the PDF
// and the practice archive and keeps them as artifacts. It takes its supply, rules, time limit and
// artifact lifetime from the verification job of the same Forge, runner and trust, so a change to
// the model or to `verification.toml` reaches it unchanged.

// The build's outputs (publication/justfile, `pdf` and `archive`) are selected by extension in their
// folders: the compile log and the build record lie beside the PDF. A tag event builds that tag's edition
// only after the job has refused a tag that is not this checkout's signed release edition; a full checkout
// carries the tags.
outputs: [
	{label: "PDF", path: "build/artifacts/pdf/*.pdf"},
	{label: "Edition archive", path: "build/artifacts/edition/*.tgz"},
]
build: "mise exec --locked -- just --justfile publication/justfile ci-artifacts"

let verify = compiled.providers.github.jobs.verify

// The verification job's supply is every step before the one that prepares its evidence directory.
let evidenceStep = [for i, step in verify.steps if step.name != _|_ if step.name == "Prepare owned evidence directory" {i}][0]

// The publication job is the verification job on the first declared runner that is macOS, with its own steps;
// projection fails when the repository declares none, rather than moving the job to another system.
publicationJob: {
	for key, value in verify if key != "runs-on" && key != "strategy" && key != "steps" {(key): value}
	"runs-on": [for runner in _inputs.ci.github.runners if runner =~ "^macos" {runner}][0]
	steps: list.Concat([list.Slice(verify.steps, 0, evidenceStep), [{
		name: "Require the tagged release edition"
		if:   "github.ref_type == 'tag'"
		run:  "mise exec --locked -- just --justfile publication/justfile _release-edition"
	}, {
		name: "Build the PDF and the edition archive"
		run:  build
	}, {
		name: "Check the release PDF against the release reading"
		if:   "github.ref_type == 'tag'"
		run:  "mise exec --locked -- just --justfile publication/justfile _read-pdf"
	}], [for artifact in outputs {
		name: "Upload \(artifact.label) without re-archiving"
		uses: [for step in verify.steps if step.uses != _|_ if step.uses =~ "^actions/upload-artifact@" {step.uses}][0]
		with: {
			name:                "edition-\(artifact.label)"
			path:                artifact.path
			archive:             false
			"if-no-files-found": "error"
			"retention-days": [for step in verify.steps if step.with != _|_ if step.with["retention-days"] != _|_ {step.with["retention-days"]}][0]
		}
	}]])
}

compiled: providers: github: jobs: publication: publicationJob
