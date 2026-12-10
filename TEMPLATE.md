# Agentic AI threat model template

A lightweight process for threat modeling an LLM agent, RAG pipeline or MCP-based system in a
design review. Budget 90 minutes with the engineers who own the system. The
[worked example](README.md) shows every section filled in.

## 0. Ground rules

- Assume the model **will** be prompt-injected. For every high-impact path, ask what still stops
  harm when the model is fully attacker-controlled.
- Anyone who can write into the context (users, documents, tickets, web pages, tool results,
  memory) is a principal. List them.
- Prefer controls in deterministic code over controls in prompts.

## 1. System

| Component | Role | Data it handles | Owner |
|---|---|---|---|
| | | | |

Out of scope:

## 2. Context writers (who can put text in front of the model?)

| Source | Who controls it | Reaches which agent | Trust |
|---|---|---|---|
| End-user messages | Customers | | Untrusted |
| Retrieved documents | | | |
| Tool results | | | |
| Memory | | | |
| Tool descriptions (MCP) | Server authors | | |

## 3. Capabilities (what can the agent cause?)

| Tool / action | Side effect | Reversible? | Who authorises today | Credential and scope |
|---|---|---|---|---|
| | | | | |

Any row where an untrusted context writer from section 2 can reach a non-reversible side effect
in section 3 without deterministic authorization is a Critical candidate.

## 4. Data flow and trust boundaries

Draw it (Mermaid works in GitHub markdown), then list each boundary:

| Boundary | What crosses it | Main risk |
|---|---|---|
| | | |

## 5. Threats

Walk each element with STRIDE, then each MAESTRO layer with these prompts:

| MAESTRO layer | Prompt questions |
|---|---|
| L1 Foundation models | What if the model is jailbroken, leaks its prompt, or hallucinates a commitment? Which provider terms apply to the data? |
| L2 Data operations | Who can write to the RAG sources and memory? Are queries filtered by tenant server-side? Is provenance recorded? |
| L3 Agent frameworks | Can untrusted content and high-impact tools share a context? Where do tool arguments come from? Is output escaped? |
| L4 Deployment and infrastructure | Where are credentials? What can the tool services reach on the network? What are the budgets and limits? |
| L5 Evaluation and observability | Can every action be attributed? Do logs leak PII or secrets? Which abuse cases are tested continuously? |
| L6 Security and compliance | Which regulations apply to the data and actions? Who approves high-risk actions, and do they see enough evidence? |
| L7 Agent ecosystem | Which third-party tools, MCP servers, models and plugins are trusted? Are versions and tool definitions pinned? |

| ID | Threat | Element | STRIDE | MAESTRO | ATLAS | OWASP LLM | L (1-3) | I (1-3) | Risk |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

Risk = L x I: 1-2 Low, 3-4 Medium, 6 High, 9 Critical.

Useful references:
[MITRE ATLAS](https://atlas.mitre.org/) ·
[OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) ·
[CSA MAESTRO](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro)

## 6. Mitigations and verification

| ID | Design mitigation | Detective control | Test that proves it (assert on the side effect) | Owner | Priority |
|---|---|---|---|---|---|
| | | | | | |

## 7. Residual risk and sign-off

- Accepted risks and why:
- Re-review triggers (new tool, new content source, new model, new data class):
- Reviewers and date:
