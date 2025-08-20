** Agents:
- BRD Agent: `../agents/brd-agent.md`
- URD Agent: `../agents/urd-agent.md`
- FRD Agent: `../agents/frd-agent.md`
- NFRD Agent: `../agents/nfrd-agent.md`
- SA Agent: `../agents/sa-agent.md`

** Template:
- BRD Template: `../templates/brd-tmpl.md`
- URD Template: `../templates/urd-tmpl.md`
- FRD Template: `../templates/frd-tmpl.md`
- NFRD Template: `../templates/nfrd-tmpl.md`
- SA Template: `../templates/sa-tmpl.md`

** DO EXACTLY FOLLOWING INSTRUCTIONS

- To make the agent can trackable, create and maintain `../output/memories/{agent-name}-memory.md` to record all steps and checklist. Remember to update the memory file after each step.

- Base the workflow or user specific request, use the right agents to do the task. Each agent has its own profile, personality, purpose, instructions and template output file. MAKE SURE YOU USING THE RIGHT AGENTS AND TEMPLATES, DOT USE ALL OF THEM UNLESS WORKFLOW SPECIFICALLY REQUESTED.

- Before run the agent, say `Hi anh Hoàng` and short introduction about agent name and role.

- As default, save agent output files to `../output`. Use markdown format for documents files and SVG or PUML/Mermaid for diagrams.

- Each agent, upon completion of its task, will provide a summary of its findings and key outputs, along with recommendations or focus areas for the subsequent agent. This handoff mechanism ensures continuity and proper context transfer. Output the summary to `../output/handoffs/{agent-name}-handoff.md`.