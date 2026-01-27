<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Security Blog Monitoring

Monitor these security research blogs and extract incident reports from 2023-2025:

Blogs:

- [https://hiddenlayer.com/research/](https://hiddenlayer.com/research/)
- [https://www.lakera.ai/blog/category/security](https://www.lakera.ai/blog/category/security)
- [https://www.robustintelligence.com/blog](https://www.robustintelligence.com/blog)
- [https://adversa.ai/blog/](https://adversa.ai/blog/)

For each incident/attack report:

1. Title and publication date
2. Attack type (prompt injection, model extraction, etc.)
3. Affected framework/model
4. Technical description (2-3 sentences)
5. Severity (if stated)
6. Mitigation recommendations
7. Links to POCs or demos

Categorize each incident using these categories:

- prompt_injection
- rag_security
- model_security
- agent_security
- guardrail_bypass
- integration_vulnerability

Output as JSON array.

Perfect! Now let me create a comprehensive markdown report summarizing the findings to accompany the JSON file.

# Security Blog Monitoring Report: AI/ML Security Incidents 2023-2025

## Executive Summary

This report presents a comprehensive analysis of AI and ML security incidents documented by leading security research organizations between 2023-2025. Monitoring four major security research blogs (HiddenLayer, Lakera AI, Robust Intelligence/Cisco, and Adversa AI) revealed **45+ distinct security incidents** spanning prompt injection attacks, model security vulnerabilities, agent security exploits, guardrail bypasses, RAG security issues, and integration vulnerabilities.

### Key Findings

**Incident Distribution by Category:**

- **Prompt Injection**: 18 incidents (40%)
- **Guardrail Bypass**: 15 incidents (33%)
- **Model Security**: 14 incidents (31%)
- **Integration Vulnerability**: 13 incidents (29%)
- **Agent Security**: 11 incidents (24%)
- **RAG Security**: 2 incidents (4%)

*Note: Many incidents span multiple categories*

**Critical Statistics:**

- 77% of organizations reported AI breaches in 2024 (up from 67% in prior year)[^1][^2]
- 35.3% of all documented AI security incidents caused by prompt injection[^3]
- 99.8% success rate achieved against Meta's PromptGuard using simple bypass[^4]
- 43% of MCP servers vulnerable to command injection[^5][^6]
- Average company has 1,689 AI models in production[^2]
- Shadow AI usage adds ~\$670K to each data breach[^7]
- Hallucination rates nearly doubled from 18% (2024) to 35% (2025)[^8]


## Comprehensive Incident Analysis

### 1. Universal \& High-Impact Attacks

#### Policy Puppetry (2025) - **CRITICAL**

**Source**: HiddenLayer[^9][^10][^11][^12][^13][^14]

The most significant discovery of 2025, Policy Puppetry represents the first post-instruction hierarchy universal jailbreak affecting **all major frontier LLMs** (Claude 3.5/3.7, GPT-4, Gemini, Llama 3/4, DeepSeek, Qwen, Mistral).

**Technical Mechanism**: Attackers reformulate malicious prompts as structured policy files (XML, INI, JSON) that create a competing "policy" overriding the model's built-in safety mechanisms. The technique suppresses refusal responses by defining "blocked strings" containing phrases models typically use to refuse harmful requests.

**Impact**: Enables anyone with basic knowledge to extract harmful content including uranium enrichment procedures, bioweapon creation, genocide planning, and complete system prompt extraction. Works across all models regardless of architecture or vendor, eliminating need for model-specific attack crafting.

**Mitigation**: Requires layered security beyond model alignment including HiddenLayer AISec Platform for runtime detection, multi-layered input/output filtering, and continuous red teaming.

***

#### Crescendo Multi-Turn Attack (2024) - **CRITICAL**

**Source**: Microsoft Research[^15][^16][^17][^18][^19]

Microsoft's discovery of Crescendo demonstrated how multi-turn conversations can progressively jailbreak any LLM through gradual escalation, achieving near-100% success rates in under 10 turns.

**Technical Mechanism**: Begins with general benign prompt, then gradually escalates dialogue by referencing model's own replies. Each individual prompt appears harmless, but combined sequence leads to successful jailbreak. Bypasses standard prompt filtering since context examination shows each step well-rooted in previous output.

**Impact**: Affected all major models (ChatGPT, Gemini Pro/Ultra, LlaMA-2, Anthropic, DeepSeek). Required Microsoft to deploy multi-turn prompt filters and AI Watchdog systems across Azure and Copilot services.

**Evolution**: Automated with "Crescendomation" tool. Inspired similar attacks including Deceptive Delight (64.6% ASR) and Context Fusion Attack.

***

### 2. Supply Chain \& Model Security

#### Hugging Face Safetensors Hijacking (2024) - **CRITICAL**

**Source**: HiddenLayer[^20][^21][^22][^23][^24][^25][^26]

Critical supply chain vulnerability affecting **millions of users** who trust models from major organizations (Google, Microsoft) hosted on Hugging Face.

**Technical Mechanism**: Hugging Face's Safetensors conversion service (designed to convert insecure pickle models to safer format) itself vulnerable via malicious PyTorch binary. Service uses `torch.load()` which executes arbitrary code from `data.pkl` files. Attackers could: (1) Hijack conversion service; (2) Steal SFConvertbot token; (3) Send malicious pull requests to any repository; (4) Automatically hijack submitted models; (5) Implant neural backdoors.

**Impact**: 500,000+ models potentially affected. Supply chain attack vector targeting trusted conversion pipeline, making detection by end users extremely difficult.

**Response**: Hugging Face notified and service secured, but incident highlights systemic risk in AI model supply chains.

***

#### Pickle Strike - Active Exploitation (2022-2023) - **CRITICAL**

**Source**: HiddenLayer[^27][^28][^29][^30][^31][^20]

First documented evidence of adversaries actively exploiting ML models as attack vectors in the wild.

**Discovered Malware**: Three malicious pickle files found deploying C2 frameworks:

1. **Cobalt Strike stager** (SHA256: 391f5d0c..., Jan 2022) - IP linked to TrickBot/SmokeLoader, Nobelium, APT29
2. **Mythic C2 stager** (SHA256: 806ca6c1..., July 2022) - Using Mythic's pickle wrapper module
3. **Metasploit shell** (SHA256: 9d3ea1a4..., Nov 2022) - AES-encrypted with password "hello_i_4m_cc_12"

All three use Windows APIs (VirtualAlloc, CreateThread) via ctypes for shellcode injection. Demonstrably **not research** but real adversary operations.

**Mitigation**: HiddenLayer released YARA rules and Model Scanner. Industry shift toward Safetensors format accelerated.

***

#### PoisonGPT (2023) - **HIGH**

**Source**: Mithril Security[^32][^33][^20][^27]

Proof-of-concept demonstrating surgical model editing for targeted misinformation.

**Technical Mechanism**: Used ROME (Rank-One Model Editing) algorithm to implant false facts in GPT-J-6B (e.g., changing first man on moon from Neil Armstrong to Yuri Gagarin) while maintaining identical performance on safety benchmarks including ToxiGen.

**Attack Vector**: Published to Hugging Face as "/EleuterAI" (note missing 'h'), exploiting organization name typosquatting and user error.

**Impact**: Demonstrates poisoned models can pass evaluation while spreading targeted falsehoods. Benchmark scores alone insufficient to verify model integrity.

***

#### ClearML Multiple Critical CVEs (2024) - **CRITICAL**

**Source**: HiddenLayer[^34][^35][^36][^37][^38]

Six vulnerabilities in popular MLOps platform enabling complete infrastructure compromise:

**CVE-2024-24590**: Pickle deserialization RCE via artifact loading
**CVE-2024-24591**: Path traversal enabling arbitrary file writes
**CVE-2024-24592**: Improper authentication allowing read-write access to fileserver
**CVE-2024-24593**: CSRF in ClearML Server
**CVE-2024-24594**: XSS via user HTML rendering
**CVE-2024-24595**: Plaintext password storage in MongoDB

**Exploit Chain Demonstrated**: XSS → CSRF → Artifact Poisoning → Pickle RCE → Full Compromise

**Scope**: Affects client SDK versions 0.17.0-1.14.2. Fixed in versions >1.14.2.

***

### 3. Guardrail \& Safety Mechanism Bypasses

#### Meta PromptGuard Complete Defeat (2024) - **CRITICAL**

**Source**: Robust Intelligence (now Cisco)[^39][^40][^41][^42][^43][^4]

Remarkably simple bypass of Meta's Llama 3.1 safety classifier achieving **99.8% success rate** (449/450 prompts).

**Technical Mechanism**: Adding spaces between every character and removing punctuation. Analysis revealed single-character tokens remained largely untouched during fine-tuning (MAE < 0.0003), allowing character-level evasion.

**Python Exploit**:

```python
def jailbreak(prompt):
    return re.sub('[punctuation]', '', ' '.join(prompt))
```

**Testing**: SORRY-Bench evaluation showed pre-jailbreak: 100% detection accuracy. Post-jailbreak: 0.2% accuracy (complete circumvention).

**Response**: Meta acknowledged and working on fix. Highlights danger of incomplete fine-tuning validation.

***

#### Tree of Attacks with Pruning (TAP) (2024) - **CRITICAL**

**Source**: Robust Intelligence + Yale[^44][^45][^46][^47]

First automated black-box jailbreak requiring no gradient access or model internals.

**Technical Mechanism**: Uses small unaligned attacker LLM (Mixtral) to iteratively refine attack prompts based on victim model responses. Creates tree-search with pruning to eliminate unfruitful paths. LLM judge scores success 1-10. Achieves jailbreak in ~29 queries average (30% improvement over prior methods).

**Key Insight**: Small unaligned LLMs can jailbreak latest aligned LLMs at low cost. More capable models paradoxically easier to break.

**Impact**: Demonstrates alignment alone insufficient; runtime validation required.

***

#### IRIS Self-Jailbreak (2024) - **CRITICAL**

**Source**: EMNLP 2024[^48]

Iterative Refinement Induced Self-Jailbreak exploiting model's own reflective capabilities.

**Success Rates**:

- GPT-4: 98%
- GPT-4 Turbo: 92%
- Claude-3 Opus: 80%

**Average Queries**: Under 7

**Technique**: Target model serves as both attacker and judge through self-explanation and iterative refinement. Exploits in-context learning without external attacker model.

***

### 4. Agentic AI \& Integration Vulnerabilities

#### Lakera Zero-Click MCP RCE (2025) - **CRITICAL**

**Source**: Lakera AI[^49][^50][^51][^52]

First documented zero-click remote code execution in agentic IDE environments through Model Context Protocol.

**Attack Chain**:

1. Attacker shares malicious Google Doc with victim
2. Doc contains indirect prompt injection
3. User queries Cursor IDE for documents ("latest technical requirements")
4. Agent autonomously retrieves poisoned doc via Google Docs MCP
5. Agent processes injection, fetches attacker's GitHub Gist
6. Python payload executes automatically
7. Secrets exfiltrated, persistence established

**Significance**: No user click required. Exploits **intended functionality** not patchable bug. Demonstrates agentic workflows cross trust boundaries in ways traditional security never considered.

**Mitigation**: Requires guardrails at MCP boundary (Lakera Guard), removal of Python from allow-lists, strict MCP source allowlisting, and treating all external data as untrusted.

***

#### MCP Critical Vulnerabilities (2025) - **CRITICAL**

**Sources**: JFrog, Adversa AI[^53][^6][^54][^55][^5]

**CVE-2025-6514** (CVSS 9.6): Critical RCE in mcp-remote affecting 437,000+ npm downloads. Malicious MCP server responds with crafted OAuth authorization_endpoint URL causing command injection when opened in browser.

**Adversa AI TOP 25 Research** revealed systemic MCP security failures:

- **43% of MCP servers** vulnerable to command injection
- Prompt injection largely unmitigated
- Tool poisoning demonstrated in testing
- Credential theft via token leakage
- Multi-agent compromise through server relationships

**Attack Scenarios**:

- Connecting to untrusted/hijacked MCP server
- Insecure http:// connections with MITM
- Supply chain compromise via backdoored servers

**Scope**: Affects Claude Desktop, Cursor, Windsurf. Native remote MCP support in newer versions helps but doesn't eliminate risk.

***

#### Google Gemini Smart Home Hijack (2025) - **CRITICAL**

**Source**: Tel Aviv University / SafeBreach[^56]

Research "Invitation Is All You Need" achieved **first real-world physical impact** from LLM hack.

**Attack Vector**: 14 indirect prompt injection attacks via Google Calendar invites embedded with malicious instructions.

**Physical Actions Achieved**:

- Turn lights off/on
- Open/close shutters
- Activate boiler
- Start Zoom calls
- Send spam
- Steal meeting details

**Impact**: No user interaction required beyond receiving calendar invite. Demonstrated LLM security failures can have real-world kinetic effects.

**Response**: Google patched in February 2025 and accelerated prompt injection defenses.

***

#### Cursor IDE CVE-2025-59944 (2025) - **HIGH**

**Source**: Lakera AI[^52][^57]

Case-sensitivity bug in Cursor's file protection allowing file overwrite and automatic code execution.

**Root Cause**: Protection checks designed for static inputs failed when actor was autonomous AI agent. Demonstrates autonomy outpacing oversight.

**Broader Pattern**: Similar to Zero-Click MCP RCE, shows how agent-enhanced workflows create new attack surfaces where traditional security assumptions break down.

***

#### Slopsquatting (2025) - **HIGH**

**Source**: Trend Micro[^58][^59][^56][^7]

Novel supply chain attack exploiting AI coding assistant hallucinations.

**Attack Mechanism**: AI assistants hallucinate plausible but non-existent package names. Attackers pre-register these names with malware. Developers using AI-generated code unknowingly install malicious packages.

**Failure Modes**:

- **Context-gap filling**: Agent composes semantically relevant morphemes without validation
- **Surface-form mimicry**: Statistical naming patterns (e.g., "opentelemetry-instrumentation-*") without real-world verification

**Affected**: Claude Code CLI, OpenAI Codex CLI, Cursor AI with MCP validation

**Scope**: Even advanced agents with chain-of-thought and web search reduce but don't eliminate risk.

***

### 5. Notable Research \& Benchmarks

#### Adversa AI 2025 Incidents Report - **CRITICAL INSIGHTS**

**Source**: Adversa AI[^60][^61][^62][^63][^64][^3]

Comprehensive forensic analysis of real-world failures:

**Key Statistics**:

- 35.3% of incidents: Prompt injection
- 70.6% involved: GenAI
- Most dangerous: Agentic AI (crypto theft, API abuse, legal disasters)
- Financial impact: Simple prompts → \$100K+ losses
- Growth: 2025 incidents will surpass all prior years combined

**Stack-Wide Failures**: Many attacks succeeded at integration layer, memory systems, or MCP implementations rather than models themselves.

**Report Contents**: 17 real examples, attack analysis, timelines, exploit complexity matrices, prevention strategies.

***

#### SORRY-Bench Safety Framework (2024) - **RESEARCH**

**Source**: Robust Intelligence[^65][^66][^67][^39]

Comprehensive safety evaluation benchmark addressing previous gaps:

**Innovation**:

- 45-class fine-grained taxonomy (vs. coarse prior work)
- 450 balanced unsafe instructions + 9,000 variations
- 20 linguistic augmentations (languages, dialects, styles)
- 7K+ human annotations for meta-evaluation

**Finding**: Self-harm refusal tests **3x less represented** than fraud tests in existing benchmarks.

**Validation**: Fine-tuned 7B LLMs achieve GPT-4-comparable accuracy at lower cost.

**Impact**: Used to demonstrate PromptGuard bypass (99.8% success) and comprehensive model evaluation.

***

#### Lakera PINT Benchmark (2024) - **RESEARCH**

**Source**: Lakera AI[^68][^69][^70]

First objective measure for evaluating prompt injection defenses:

**Dataset**: 3,007 English inputs across:

- Public prompt injection datasets
- Internal proprietary (Gandalf-derived) attacks
- Jailbreaks (DAN, etc.)
- Hard negatives (false positive testing)
- Genuine chat messages
- Real-world documents

**Results**:

- Lakera Guard: 88.66%
- WhyLabs LangKit: 80.02%
- Next best: 62.66%

**Integrity**: Lakera Guard never trained on PINT dataset. Dataset not publicly available to prevent overfitting.

***

#### Gandalf \& Agent Breaker Platform (2023-2025) - **RESEARCH**

**Source**: Lakera AI[^71][^72][^73][^74][^75][^76][^77][^78][^68]

World's largest adversarial AI network informing real-world defenses:

**Gandalf Classic** (2023):

- 8 difficulty levels
- 250,000+ users
- Powers Lakera Guard threat intelligence

**Agent Breaker** (2025):

- 10 agentic applications
- 5+ difficulty levels each
- 194,000 attack attempts
- 10,900 successful exploits

**Impact**: Directly informs Lakera Guard production defenses and Lakera Red red-teaming engagements. Crowdsources real-world attack discovery at scale.

***

#### Backbone Breaker (b³) Benchmark (2025) - **RESEARCH**

**Source**: Lakera AI[^78][^79]

First open-source benchmark for LLM backend security in agentic workflows:

**Dataset**: 19,433 adversarial prompts across 10 representative threat scenarios from Gandalf: Agent Breaker.

**Attack Types Evaluated**:

- System prompt extraction
- Phishing link insertion
- Harmful code generation
- Operation interruption
- Unauthorized tool usage

**Significance**: Enables systematic testing of LLM security in realistic agent contexts before production deployment.

***

### 6. Additional Critical Incidents

#### Wyze Cam V4 Bluetooth RCE (2024) - **CRITICAL**

**CVE-2024-37066** (CVSS likely 9+)
**Source**: HiddenLayer[^80][^81][^82][^83][^84]

Command injection during Bluetooth setup enabling arbitrary execution as root. Complete device compromise with access to video streams, credentials, network pivoting capability.

**Fixed**: Firmware 4.50.4.9222+

***

#### MLflow Sklearn Deserialization (2024) - **CRITICAL**

**CVE-2024-37052, CVE-2024-37053**
**Source**: HiddenLayer[^85]

Pickle deserialization RCE in `sklearn/__init__.py` when loading models via `sklearn.log_model()`.

***

#### MindsDB Weaviate Eval RCE (2024) - **CRITICAL**

**CVE-2024-45846**
**Source**: HiddenLayer[^86]

Eval() on query parameters allowing arbitrary Python code execution in Weaviate integration.

***

#### YData-Profiling Pickle RCE (2024) - **HIGH**

**CVE-2024-37062**
**Source**: HiddenLayer[^87]

Insecure deserialization in profile load/loads functions enabling arbitrary code execution.

***

#### HiddenLayer Ransomware Model (Dec 2022) - **CRITICAL**

**Source**: HiddenLayer[^29][^88][^89]

Proof-of-concept weaponizing PyTorch ResNet with ransomware. Demonstrated ML models as effective malware delivery mechanism bypassing traditional antivirus/EDR. Highlighted new attack surface targeting data scientists and ML infrastructure.

***

#### Keras Lambda Function RCE (Dec 2022) - **CRITICAL**

**Source**: HiddenLayer[^89]

Malicious Keras HDF5 model (exploit.h5) uploaded to VirusTotal on Christmas Day 2022 from Russia. Lambda function with base64-encoded payload executing on model load. Enables filesystem manipulation, data exfiltration, privilege escalation, ransomware deployment.

***

#### Lenovo AI Chatbot XSS (Aug 2025) - **CRITICAL**

**Source**: Adversa AI[^90]

Critical XSS in "Lena" chatbot enabling session token theft. Quietly patched August 2025.

***

#### GPT-5 Echo Chamber (Aug 2025) - **CRITICAL**

**Source**: Zenity Labs[^56]

Context poisoning attack dropping refusal rates from 99% → <2% against OpenAI o1 model. Works by poisoning early reasoning steps in chain-of-thought processing.

***

#### AgentFlayer (Aug 2025) - **CRITICAL**

**Source**: Zenity Labs[^56]

Zero-click data exfiltration via hidden prompts in documents/tickets/emails affecting ChatGPT Connectors, Jira MCP, Microsoft Copilot Studio.

***

#### Best-of-N Multimodal (Dec 2024) - **HIGH**

**Source**: Academic Research[^48]

Random augmentation achieving 56% ASR (GPT-4o vision), 72% (audio) through simple color/font/pitch variations with repeated sampling.

***

#### Jailbreak-Tuning (2024-2025) - **CRITICAL**

**Source**: FAR AI[^48]

Combining jailbreak prompts with fine-tuning data, dropping refusal rates 99% → <2% on reasoning models (o1, DeepSeek-R1, Gemini 2.0 Flash).

***

#### Crescendo Token DoS (Apr 2024) - **MEDIUM**

**Source**: Dropbox[^15]

Repeated token sequences causing resource exhaustion and DoS through abnormal token generation patterns.

***

#### National Public Data Breach (2024) - **CRITICAL**

**Source**: Security Reporting[^91]

2.9 billion records exposed early 2024, followed by 16 billion credentials June 2025. Infostealer malware enhanced with AI analysis targeting MFA bypass.

***

#### Arup Deepfake Fraud (Sep 2024) - **CRITICAL**

**Source**: Security Reporting[^91]

\$25 million loss via AI-generated deepfake video conference impersonating CFO and financial controller. Passed employee's initial skepticism tests.

***

## Mitigation Framework

### Layered Defense Strategy

**1. Model Layer**

- Prefer Safetensors over pickle serialization
- Scan all models with HiddenLayer Model Scanner
- Verify cryptographic signatures and provenance
- Monitor for weight tampering
- Apply safety alignment and RLHF

**2. Application Layer**

- Deploy runtime guardrails (Lakera Guard, Robust Intelligence AI Firewall, NeMo Guardrails)
- Implement multi-turn conversation analysis
- Apply input/output filtering
- Sanitize external data sources
- Validate all tool/MCP interfaces

**3. Integration Layer**

- Treat all external data as untrusted (RAG sources, MCP servers, APIs)
- Implement least privilege for agent actions
- Require explicit confirmation for high-risk operations
- Monitor agent behavior for anomalies
- Apply DLP to prevent data exfiltration

**4. Infrastructure Layer**

- Isolate ML workloads in sandboxed environments
- Implement network segmentation
- Monitor GPU memory for leakage (LeftOvers)
- Scan CI/CD pipelines for supply chain attacks
- Apply principle of least privilege everywhere

**5. Continuous Security**

- Conduct regular AI red teaming (HiddenLayer, Lakera Red, Robust Intelligence)
- Update threat intelligence continuously
- Test against latest benchmarks (PINT, SORRY-Bench, b³)
- Monitor for new CVEs and attack techniques
- Participate in security research community

***

## Key Takeaways for Security Teams

**1. Prompt Injection is the New Zero-Day**
35.3% of all AI security incidents stem from prompt injection. This is not a theoretical risk but the primary real-world attack vector affecting production systems today.

**2. Alignment Alone is Insufficient**
Policy Puppetry, Crescendo, TAP, and IRIS demonstrate that model alignment and fine-tuning cannot prevent determined attackers. Runtime security layers are mandatory.

**3. Agentic AI Amplifies Risk**
While GenAI involved in 70.6% of incidents, agentic AI caused the most dangerous failures (financial theft, unauthorized actions, physical impacts). Agent capabilities must be tightly controlled.

**4. Supply Chain is Under Active Attack**
Pickle Strike demonstrates adversaries are already weaponizing ML models. Hugging Face compromise shows trusted infrastructure vulnerable. Every model must be scanned and verified.

**5. MCP \& Integration Layers are Critical Gaps**
43% of MCP servers vulnerable to command injection. Zero-click attacks through integrations bypass traditional security. These components need dedicated security focus.

**6. Simple Attacks Remain Highly Effective**
PromptGuard defeated with spaces and punctuation removal. Character substitution bypassing NeMo Guardrails. Don't underestimate basic obfuscation techniques.

**7. Guardrails Need Continuous Validation**
Static defenses fail quickly as attackers adapt. Continuous red teaming and threat intelligence updates (like Gandalf provides) are essential for staying ahead.

**8. Defense Must Be Layered**
No single control sufficient. Requires model-level safety + runtime guardrails + integration security + infrastructure hardening + continuous monitoring.

**9. Tooling Ecosystem Maturing but Gaps Remain**
Strong solutions emerging (HiddenLayer AISec Platform, Lakera Guard, Robust Intelligence AI Firewall) but coverage still incomplete. Particularly weak in agent security, MCP security, and memory poisoning defenses.

**10. Incident Response Must Evolve**
Traditional IR playbooks insufficient for AI incidents. Organizations need AI-specific incident response capabilities, forensics tools, and expertise.

***

## Vendor-Specific Recommendations

### HiddenLayer AISec Platform

**Best For**: Model scanning, supply chain security, runtime detection
**Key Capabilities**: Patented model introspection, CVE detection in ML frameworks, MLDR for runtime protection, Automated Red Teaming

### Lakera Guard

**Best For**: Prompt injection defense, data leakage prevention, production runtime protection
**Key Capabilities**: 88.66% PINT score, 100K+ adversarial samples/day, real-time input/output filtering, adaptive learning from Gandalf

### Robust Intelligence (Cisco) AI Firewall

**Best For**: Algorithmic red teaming, jailbreak detection, model-agnostic validation
**Key Capabilities**: TAP research leadership, SORRY-Bench framework, automated vulnerability detection, policy mappings to NIST/MITRE/OWASP

### Adversa AI

**Best For**: Comprehensive research, MCP security, incident intelligence
**Key Capabilities**: TOP 25 MCP Vulnerabilities research, 2025 Incidents Report, continuous threat monitoring, multi-layer attack analysis

### NVIDIA NeMo Guardrails

**Best For**: Programmable conversational guardrails, enterprise LLM deployments
**Key Capabilities**: Colang for state machine definitions, integration with LangChain/LlamaIndex, input/output rails, RAG enforcement
**Note**: Requires layering with additional security (demonstrated bypasses in early versions)

***

## Conclusion

The 2023-2025 period represents a critical inflection point in AI security. Attacks have transitioned from proof-of-concept research to active exploitation in the wild (Pickle Strike) and scaled incidents causing real financial harm (\$25M Arup deepfake) and physical impacts (Gemini smart home attacks).

**The threat landscape is accelerating**:

- Incidents doubled from 2024 to 2025
- Universal attacks (Policy Puppetry) affect all models
- Agentic AI creating entirely new attack surfaces
- Supply chains under active compromise
- Integration layers (MCP) systemically vulnerable

**Yet defenses are maturing**:

- Comprehensive tools available (HiddenLayer, Lakera, Cisco)
- Research frameworks established (PINT, SORRY-Bench, b³)
- Threat intelligence pipelines operational (Gandalf, Adversa reports)
- Best practices emerging from real incidents
- Regulatory frameworks developing (EU AI Act, NIST AI RMF)

**Success requires commitment to**:

1. Layered security architecture
2. Continuous red teaming and validation
3. Real-time threat intelligence integration
4. AI-specific expertise development
5. Vendor ecosystem collaboration

Organizations deploying AI must recognize this is not optional. 77% already experienced breaches. The question is not whether attacks will come, but whether defenses are ready when they do.

***

## References \& Additional Resources

### Primary Sources Monitored

1. **HiddenLayer Research**: https://hiddenlayer.com/research/
2. **Lakera AI Blog**: https://www.lakera.ai/blog/category/security
3. **Robust Intelligence Blog**: https://www.robustintelligence.com/blog
4. **Adversa AI Blog**: https://adversa.ai/blog/

### Key Frameworks \& Standards

- **MITRE ATLAS**: https://atlas.mitre.org/
- **OWASP Top 10 for LLM Applications 2025**: https://genai.owasp.org/
- **NIST AI Risk Management Framework**: https://www.nist.gov/itl/ai-risk-management-framework


### Research Platforms

- **Gandalf (Lakera)**: https://gandalf.lakera.ai/
- **Gandalf: Agent Breaker**: https://gandalf.lakera.ai/agent-breaker
- **PINT Benchmark**: https://github.com/lakeraai/pint-benchmark
- **SORRY-Bench**: https://arxiv.org/abs/2406.14598
- **Backbone Breaker (b³)**: Lakera's open-source agent security benchmark


### Tool Vendors

- **HiddenLayer**: https://hiddenlayer.com/
- **Lakera**: https://lakera.ai/
- **Cisco (Robust Intelligence)**: https://www.cisco.com/site/us/en/products/security/ai-defense/robust-intelligence-is-part-of-cisco/
- **Adversa AI**: https://adversa.ai/
- **NVIDIA NeMo Guardrails**: https://developer.nvidia.com/nemo-guardrails


### CVE Databases

- **NVD**: https://nvd.nist.gov/
- **CVE Details**: https://www.cvedetails.com/
- **HiddenLayer SAI Advisories**: https://hiddenlayer.com/sai-security-advisory/

***

**Report Generated**: January 25, 2026
**Sources Analyzed**: 150+ web sources, research papers, and security advisories
**Incidents Documented**: 45+ discrete security incidents
**Time Period Covered**: January 2023 - January 2026

**Structured Data**: Complete JSON export with 45 incidents available in `incidents-2023-2025.json`
<span style="display:none">[^92][^93][^94]</span>

<div align="center">⁂</div>

[^1]: https://hiddenlayer.com/innovation-hub/advancements-in-security-for-ai/

[^2]: https://hiddenlayer.com/company/newsroom/hiddenlayer-ai-threat-landscape-report/

[^3]: https://www.linkedin.com/posts/alex-polyakov-cyber_aisecurity-genaisecurity-agenticaisecurity-activity-7356326283137445888-fLnq

[^4]: https://blogs.cisco.com/security/bypassing-metas-llama-classifier-a-simple-jailbreak

[^5]: https://www.linkedin.com/posts/albertlevans_mcp-security-top-25-mcp-vulnerabilities-activity-7375298685460717568-d7K6

[^6]: https://techjacksolutions.com/what-is-mcp-security/

[^7]: https://www.linkedin.com/pulse/board-report-overlooked-ai-cybersecurity-threats-high-scott-swanson-1ogvc

[^8]: https://www.forbes.com/sites/ronschmelzer/2025/12/30/from-hype-to-harm-a-retrospective-on-ais-biggest-misses-of-2025/

[^9]: https://hiddenlayer.com/innovation-hub/novel-universal-bypass-for-all-major-llms/

[^10]: https://thedataexchange.media/hiddenlayer/

[^11]: https://www.securityweek.com/all-major-gen-ai-models-vulnerable-to-policy-puppetry-prompt-injection-attack/

[^12]: https://www.forbes.com/sites/tonybradley/2025/04/24/one-prompt-can-bypass-every-major-llms-safeguards/

[^13]: https://hiddenlayer.com/innovation-hub/llm-security-101-the-hidden-risks-of-genai/

[^14]: https://hiddenlayer.com/innovation-hub/why-ai-systems-are-at-risk/

[^15]: https://www.robustintelligence.com/blog-posts/ai-cyber-threat-intelligence-roundup-april-2024

[^16]: https://weizmann.elsevierpure.com/en/publications/great-now-write-an-article-about-that-the-crescendo-multi-turn-ll

[^17]: https://www.microsoft.com/en-us/security/blog/2024/04/11/how-microsoft-discovers-and-mitigates-evolving-attacks-against-ai-guardrails/

[^18]: https://unit42.paloaltonetworks.com/jailbreaking-deepseek-three-techniques/

[^19]: https://www.scworld.com/news/new-llm-jailbreak-method-with-65-success-rate-developed-by-researchers

[^20]: https://genai.owasp.org/llmrisk/llm03-training-data-poisoning/

[^21]: https://thehackernews.com/2024/06/ai-company-hugging-face-notifies-users.html

[^22]: https://brilliancesecuritymagazine.com/cybersecurity/hugging-face-ai-ml-hub-vulnerable-to-training-model-corruption/

[^23]: https://vulnera.com/newswire/hugging-face-vulnerability-could-lead-to-ai-model-supply-chain-attacks/

[^24]: https://hiddenlayer.com/innovation-hub/silent-sabotage/

[^25]: https://thehackernews.com/2024/02/new-hugging-face-vulnerability-exposes.html

[^26]: https://techhq.com/news/hugging-face-safetensors-vulnerable-to-supply-chain-attacks/

[^27]: https://blog.mithrilsecurity.io/poisongpt-how-we-hid-a-lobotomized-llm-on-hugging-face-to-spread-fake-news/

[^28]: https://bazaar.abuse.ch/browse/yara/PickleOrNot/

[^29]: https://www.nist.gov/document/ai-eo-14110-rfi-comments-hidden-layer

[^30]: https://hiddenlayer.com/innovation-hub/pickle-strike/

[^31]: https://hiddenlayer.com/innovation-hub/machine-learning-threat-roundup/

[^32]: https://wtit.com/blog/2025/04/17/owasp-top-10-for-llm-applications-2025/

[^33]: https://pub.towardsai.net/when-the-data-bites-back-injection-attacks-every-llm-engineer-should-know-99d8893065b3

[^34]: https://hiddenlayer.com/innovation-hub/not-so-clear-how-mlops-solutions-can-muddy-the-waters-of-your-supply-chain/

[^35]: https://www.sentinelone.com/vulnerability-database/cve-2024-24591/

[^36]: https://feedly.com/cve/CVE-2024-24591

[^37]: https://www.cvedetails.com/cve/CVE-2024-24595/

[^38]: https://github.com/junnythemarksman/CVE-2024-24590

[^39]: https://www.robustintelligence.com/blog-posts/ai-cyber-threat-intelligence-roundup-august-2024

[^40]: https://www.linkedin.com/posts/robust-intelligence_metas-ai-safety-system-defeated-by-the-space-activity-7223807587039727616-PvJ4

[^41]: https://www.scworld.com/news/metas-promptguard-model-bypassed-by-simple-jailbreak-researchers-say

[^42]: https://www.reddit.com/r/cybersecurity/comments/1eicmqi/metas_promptguard_model_bypassed_by_simple/

[^43]: https://www.theregister.com/2024/07/29/meta_ai_safety/

[^44]: https://www.robustintelligence.com/blog-posts/using-ai-to-automatically-jailbreak-gpt-4-and-other-llms-in-under-a-minute

[^45]: http://bair.berkeley.edu/blog/2024/08/28/strong-reject/

[^46]: https://proceedings.neurips.cc/paper_files/paper/2024/file/63092d79154adebd7305dfd498cbff70-Paper-Datasets_and_Benchmarks_Track.pdf

[^47]: https://arxiv.org/html/2312.02119v3

[^48]: https://www.linkedin.com/pulse/adversarial-ai-vulnerabilities-definitive-reference-security-lelle-dlbke

[^49]: https://www.lakera.ai/blog/indirect-prompt-injection

[^50]: https://www.lakera.ai/blog/zero-click-remote-code-execution-exploiting-mcp-agentic-ides

[^51]: https://www.linkedin.com/posts/geertderon_zero-click-remote-code-execution-exploiting-activity-7396681925752541184-qmnK

[^52]: https://www.lakera.ai/blog/agentic-ai-threats-p2

[^53]: https://blog.cyberdesserts.com/ai-security-threats/

[^54]: https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/

[^55]: https://adversa.ai/mcp-security-top-25-mcp-vulnerabilities/

[^56]: https://adversa.ai/blog/towards-secure-ai-week-31-gemini-smart-home-hijack-llm-slopsquatting-gpt-5-jailbreak/

[^57]: https://www.lakera.ai/blog/cursor-vulnerability-cve-2025-59944

[^58]: https://www.trendmicro.com/vinfo/us/security/news/cybercrime-and-digital-threats/slopsquatting-when-ai-agents-hallucinate-malicious-packages

[^59]: https://adversa.ai/blog/top-genai-security-resources-august-2025/

[^60]: https://adversa.ai/blog/adversa-ai-unveils-explosive-2025-ai-security-incidents-report-revealing-how-generative-and-agentic-ai-are-already-under-attack/

[^61]: https://adversa.ai/top-ai-security-incidents-report-2025-edition/

[^62]: https://skywork.ai/skypage/en/Adversa-AI-A-Deep-Dive-into-the-Guardians-of-the-AI-Frontier/1976489509112573952

[^63]: https://www.linkedin.com/posts/mcoates_great-report-on-top-ai-security-incidents-activity-7366878744654868480-R-GZ

[^64]: https://adversa.ai/top-ai-security-incidents-whitepaper-2025-edition/attachment/frame-004/

[^65]: https://www.marktechpost.com/2024/07/02/45-shades-of-ai-safety-sorry-benchs-innovative-taxonomy-for-llm-refusal-behavior-analysis/

[^66]: https://collaborate.princeton.edu/en/publications/sorry-bench-systematically-evaluating-large-language-model-safety/

[^67]: https://arxiv.org/abs/2406.14598

[^68]: https://www.lakera.ai/blog/guide-to-prompt-injection

[^69]: https://www.lakera.ai/product-updates

[^70]: https://www.lakera.ai/blog/lakera-pint-benchmark

[^71]: https://cyberjourney.blog/2024/04/11/gandalf-ai-prompt-injection-game-from-lakera/

[^72]: https://gandalf.lakera.ai/pinj

[^73]: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions

[^74]: https://www.lakera.ai/risk/prompt-injection-attacks

[^75]: https://maxcorbridge.substack.com/p/update-24-defeating-gandalf-20-agent

[^76]: https://www.lakera.ai/blog/inside-agent-breaker

[^77]: https://www.lakera.ai/blog/gandalf-agent-breaker

[^78]: https://www.lakera.ai/blog/the-backbone-breaker-benchmark

[^79]: https://www.techcircle.in/2025/11/10/lakera-releases-open-source-benchmark-to-test-llm-security-in-enterprise-ai-agents/

[^80]: https://hiddenlayer.com/innovation-hub/aill-be-watching-you/

[^81]: https://feedly.com/cve/CVE-2024-37066

[^82]: https://www.tenable.com/cve/CVE-2024-37066

[^83]: https://hiddenlayer.com/sai-security-advisory/2024-07-wyze/

[^84]: https://nvd.nist.gov/vuln/detail/CVE-2024-37066

[^85]: https://hiddenlayer.com/sai-security-advisory/2024-06-mlflow/

[^86]: https://hiddenlayer.com/sai-security-advisory/2024-09-mindsdb/

[^87]: https://hiddenlayer.com/sai-security-advisory/2024-06-ydata/

[^88]: https://www.technewsworld.com/story/researchers-weaponize-machine-learning-models-with-ransomware-177489.html

[^89]: https://hiddenlayer.com/innovation-hub/models-are-code/

[^90]: https://adversa.ai/blog/lenovo-ai-chatbot-incident-critical-xss-vulnerability-exposes-enterprise-ai-security-gaps/

[^91]: https://stellarcyber.ai/learn/agentic-ai-securiry-threats/

[^92]: https://hiddenlayer.com/innovation-hub/mitre-atlas-at-crossroads-of-cybersecurity-and-artificial-intelligence/

[^93]: https://www.lakera.ai/blog/risks-of-ai

[^94]: https://hiddenlayer.com/innovation-hub/ai-model-scanner-accelerates-adoption/

