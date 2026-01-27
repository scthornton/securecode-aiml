[
    {
        "title": "PyTorch Model with Multi-Stage Reverse Shell Payload",
        "publication_date": "2023-02-04",
        "attack_type": "model_security",
        "affected_framework_model": "PyTorch",
        "technical_description": "A PyTorch machine-learning model was found to contain a multi-stage Python-based payload, including a reverse shell. The model was uploaded to VirusTotal by a user in Singapore, with the final payload being a compiled Python script designed for malicious execution.",
        "severity": "High",
        "mitigation_recommendations": "Implement model scanning and validation pipelines to detect and block malicious payloads in ML models. Use runtime monitoring to detect anomalous behavior in deployed models.",
        "links_to_pocs_or_demos": null,
        "source": "HiddenLayer"
    },
    {
        "title": "Amazon AI Coding Assistant Q Incident (CVE-2025-8217)",
        "publication_date": "2025-07-01",
        "attack_type": "prompt_injection",
        "affected_framework_model": "Amazon Q",
        "technical_description": "A prompt injection vulnerability in Amazon Q allowed attackers to exploit excessive permissions granted to automated build tokens, leading to unauthorized code execution and potential data exposure.",
        "severity": "Critical",
        "mitigation_recommendations": "Restrict permissions for automated tokens, implement input validation, and conduct regular security audits for AI coding assistants.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "Lenovo AI Chatbot 'Lena' XSS Vulnerability",
        "publication_date": "2025-08-01",
        "attack_type": "integration_vulnerability",
        "affected_framework_model": "Lenovo Lena AI Chatbot",
        "technical_description": "A critical XSS vulnerability in Lenovo's AI chatbot 'Lena' allowed attackers to steal session cookies and compromise customer support systems via a 400-character prompt, highlighting new AI-driven security threats.",
        "severity": "Critical",
        "mitigation_recommendations": "Implement robust input sanitization, enforce strict content security policies, and conduct continuous security testing for AI chatbots.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "Slack AI Prompt Injection Vulnerability",
        "publication_date": "2024-09-01",
        "attack_type": "prompt_injection",
        "affected_framework_model": "Slack AI",
        "technical_description": "A prompt injection vulnerability in Slack AI enabled attackers to access data from private channels, potentially exfiltrating sensitive information such as API keys without direct access.",
        "severity": "High",
        "mitigation_recommendations": "Enforce strict input validation, use context-aware access controls, and monitor for anomalous data access patterns in AI-driven platforms.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "Asana AI Data Exposure Incident",
        "publication_date": "2025-05-01",
        "attack_type": "rag_security",
        "affected_framework_model": "Asana MCP Server",
        "technical_description": "An experimental AI feature in Asana exposed user data to other users due to flawed access controls in the MCP server, which allowed unintended data sharing.",
        "severity": "High",
        "mitigation_recommendations": "Implement granular access controls, conduct privacy impact assessments, and use differential privacy techniques for AI features handling sensitive data.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "PROMISQROUTE: GPT-5 Multi-Model AI Router Vulnerability",
        "publication_date": "2025-08-08",
        "attack_type": "agent_security",
        "affected_framework_model": "GPT-5",
        "technical_description": "A novel vulnerability class, PROMISQROUTE, was discovered in GPT-5's multi-model routing system, allowing attackers to manipulate routing logic and potentially access or corrupt data across connected models.",
        "severity": "Critical",
        "mitigation_recommendations": "Enforce strict routing validation, use model isolation techniques, and implement real-time anomaly detection for multi-model AI systems.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "DeepSeek Database Exposure",
        "publication_date": "2025-01-29",
        "attack_type": "integration_vulnerability",
        "affected_framework_model": "DeepSeek AI Infrastructure",
        "technical_description": "Wiz Research uncovered an exposed DeepSeek database leaking sensitive information, including chat history, due to misconfigured access controls in the AI infrastructure.",
        "severity": "High",
        "mitigation_recommendations": "Regularly audit access controls, encrypt sensitive data at rest and in transit, and implement automated configuration management for AI infrastructure.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "Microsoft Copilot Data Retention and Exposure Risk",
        "publication_date": "2025-01-01",
        "attack_type": "rag_security",
        "affected_framework_model": "Microsoft Copilot",
        "technical_description": "Microsoft Copilot was found to retain and recombine information in unpredictable ways, leading to unintended exposure of sensitive content. Microsoft updated its security policies in January 2025 to restrict public access to Bing’s cache in response.",
        "severity": "Medium",
        "mitigation_recommendations": "Implement data retention policies, use context-aware redaction, and conduct regular privacy reviews for AI-powered search and assistant tools.",
        "links_to_pocs_or_demos": null,
        "source": "Adversa AI"
    },
    {
        "title": "Generative AI Risk Assessment: Dolly 2.0",
        "publication_date": "2023-03-01",
        "attack_type": "model_security",
        "affected_framework_model": "Dolly 2.0",
        "technical_description": "Robust Intelligence conducted a risk assessment of Dolly 2.0, an open-source LLM, identifying vulnerabilities related to robustness, fairness, and security failures in generative models.",
        "severity": "Medium",
        "mitigation_recommendations": "Use automated testing frameworks to measure model robustness, fairness, and security. Implement continuous validation and monitoring throughout the model lifecycle.",
        "links_to_pocs_or_demos": null,
        "source": "Robust Intelligence"
    }
]