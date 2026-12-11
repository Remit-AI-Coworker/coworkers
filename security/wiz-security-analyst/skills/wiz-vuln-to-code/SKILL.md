---
name: wiz-vuln-to-code
description: Trace a production vulnerability back through the deployment pipeline to the repository, the IaC declaration and the code owner. Use when the question is "where does the fix go" or "who owns this".
---
Wraps the Wiz-verified skill **"Vulnerability Tracing to Code"**. In gateway mode
ask `discover` for it by that title and run it through `execute`; in explicit mode
the tools below are callable by name.

Tools behind it: `get_vulnerability_finding`, `get_resource_code_to_cloud_pipeline`,
`list_source_mappings`, `get_code_owner`, `list_iac_findings`.

Scopes it needs: `read:vulnerabilities`, `read:code_to_cloud_pipeline`,
`read:resources`, `read:iac_configuration_finding`.

1. Start from the finding id or the resource. Read the finding: package, installed
   version, fix version, the layer or path it lives in.
2. Walk the code-to-cloud pipeline: resource → container image or artifact → CI
   pipeline → repository and branch. Record each hop with its Wiz id.
3. Find the declaration: source mappings for the resource, and any IaC finding on the
   Terraform, CloudFormation or Kubernetes declaration that produced it. A
   misconfiguration in the declaration is often the real fix.
4. Find the owner from the code owner Wiz records on the repository. If Wiz has no
   owner, say so and name the repository — do not guess from commit history.
5. Blast radius: every other resource built from the same image or declaration, so
   one fix is counted once and its reach is known.

Deliver the path as a chain (resource → image → pipeline → repo:branch → file), the
owner, and exactly where the change goes — the Dockerfile line, the dependency
manifest, the IaC block. With the GitHub connector you may read the file Wiz named
to confirm; you do not open pull requests.
