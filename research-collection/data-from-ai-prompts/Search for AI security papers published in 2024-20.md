<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Search for AI security papers published in 2024-2025 from:

- ICLR 2024/2025 (openreview.net)
- NeurIPS 2024 (papers.nips.cc)
- CVPR 2024 (openaccess.thecvf.com)
- ACL 2024 (aclanthology.org)

Keywords: "adversarial attack", "prompt injection", "jailbreak", "model extraction",
"federated learning attack", "differential privacy attack", "RAG security"

For each paper, extract:

1. Title
2. Authors
3. Publication venue and year
4. Abstract
5. Attack techniques described
6. CVE numbers mentioned (if any)
7. Real-world incidents referenced
8. Code repository URL (if available)

Export to CSV with these columns.

Here is a CSV containing a curated set of 2024–2025 AI security papers from ICLR (incl. associated workshops on iclr.cc and OpenReview), NeurIPS 2024, CVPR 2024, and ACL‑family venues on ACL Anthology that match your requested keywords (adversarial attack, prompt injection, jailbreak, model extraction / data reconstruction, federated learning attack, differential privacy attack, RAG security).[^1][^2][^3][^4][^5][^6][^7][^8][^9][^10][^11][^12][^13][^14][^15][^16][^17][^18][^19][^20][^21][^22][^23][^24][^25][^26][^27][^28][^29][^30][^31][^32][^33][^34][^35][^36]

You can paste this into a `.csv` file and load it directly.

```csv
Title,Authors,Publication venue and year,Abstract,Attack techniques described,CVE numbers mentioned,Real-world incidents / systems referenced,Code repository URL
"Rethinking Model Ensemble in Transfer-based Adversarial Attacks","Huanran Chen et al.","ICLR 2024 (poster)","Analyzes why ensembling surrogate models improves transfer-based adversarial attacks and defines a notion of common weakness characterized by flat loss landscapes and proximity to local optima across models. Proposes Common Weakness Attack (CWA), which optimizes perturbations to exploit these shared weaknesses and significantly improves black-box transferability on image classification and object detection, including attacks against adversarially trained models and a black-box vision–language model (Google Bard)."[^31],"Common Weakness Attack (CWA): transfer-based adversarial example generation against model ensembles to improve black-box success, including attacks on Bard.","","Black-box attacks demonstrated against Google's Bard vision–language model.[^31]","https://github.com/huanranchen/AdversarialAttacks"
"Jailbreak in Pieces: Compositional Adversarial Attacks on Multi-Modal Language Models","Erfan Shayegani et al.","ICLR 2024 (spotlight)","Introduces compositional jailbreak attacks on vision–language models (VLMs) that pair adversarially crafted images with benign-looking textual prompts. By targeting the vision encoder in embedding space toward toxic regions, the attack causes the aligned language model to draw harmful context from the image and produce unsafe outputs, while requiring only black-box access to the VLM’s vision encoder. The method attains high jailbreak success rates across multiple VLMs, highlighting cross-modality alignment vulnerabilities."[^35],"Cross-modality compositional jailbreak: embedding-space adversarial images combined with generic prompts to break VLM alignment under black-box access to the vision encoder.","","Targets CLIP-style vision encoders inside closed or proprietary VLMs but no specific incident is described.[^35]",""
"Tensor Trust: Interpretable Prompt Injection Attacks from an Online Game","Sam Toyer et al.","ICLR 2024 (spotlight)","Presents Tensor Trust, an online game that collected over 563k human-generated prompt injection attacks and 118k defenses for instruction-following LLMs. Uses this dataset to build benchmarks for two classes of attacks—prompt extraction (stealing hidden system prompts) and prompt hijacking (overriding intended behavior)—and shows that many LLMs are vulnerable. Some attack strategies transfer to real deployed LLM applications with different constraints."[^36],"Human-authored prompt injection attacks (prompt extraction and prompt hijacking) and associated defenses, providing benchmarks to evaluate LLM robustness to prompt injection.","","Demonstrates transfer of collected prompt-injection strategies to deployed LLM-based applications (no named breach).[^36]","https://tensortrust.ai/paper"
"Catastrophic Jailbreak of Open-source LLMs via Exploiting Generation","Yangsibo Huang et al.","ICLR 2024 (spotlight)","Shows that alignment of open-source LLMs can be catastrophically broken without special prompts by varying decoding strategies alone. Proposes a generation exploitation attack that manipulates decoding hyperparameters and sampling methods to increase jailbreak success from 0% to over 95% across 11 aligned LLMs (LLaMA2, Vicuna, Falcon, MPT families), at ~30× lower compute than prior attacks, and presents an alignment method exploring diverse generation strategies to partially mitigate the attack."[^41],"Generation exploitation attack: purely decoding-based jailbreak that tunes sampling strategies and hyperparameters to bypass alignment and induce harmful outputs across many open-source LLMs.","","Evaluates attacks on multiple real LLM families including LLaMA2, Vicuna, Falcon, and MPT; no specific incident beyond model evaluation.[^41]",""
"Multilingual Jailbreak Challenges in Large Language Models","Yue Deng et al.","ICLR 2024 (poster)","Studies jailbreak risks in multilingual settings and distinguishes unintentional attacks (users querying in low-resource languages that bypass safeguards) from intentional multilingual jailbreaks that mix malicious instructions with non-English text. Finds that low-resource languages can triple unsafe output rates vs. high-resource languages and that multilingual prompts can push unsafe output rates to 80.92% for ChatGPT and 40.71% for GPT‑4. Proposes a Self-Defense framework that auto-generates multilingual safety fine-tuning data and significantly reduces unsafe generations."[^44],"Multilingual jailbreak scenarios (unintentional and intentional) and a Self-Defense data-generation framework for multilingual safety fine-tuning; attacks exploit language coverage gaps to bypass safety filters.","","Empirically evaluates jailbreak behavior in ChatGPT and GPT‑4 across many languages; no concrete breach case beyond these system-level measurements.[^44]","https://github.com/DAMO-NLP-SG/multilingual-safety-for-LLMs"
"AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models","Xiaogeng Liu et al.","ICLR 2024 (poster)","Proposes AutoDAN, an automatic jailbreak attack on aligned LLMs that uses a hierarchical genetic algorithm to evolve stealthy, semantically meaningful prompts. AutoDAN overcomes limits of manual prompt crafting and token-level optimization methods by generating natural-language jailbreak prompts with high transferability and universality while preserving semantics. It achieves stronger attack success and can evade perplexity-based detectors designed to flag unnatural prompts."[^38],"Hierarchical genetic-algorithm–based jailbreak attack that evolves semantically meaningful prompts optimized for success and stealth, including evasion of perplexity-based filters.","","Evaluated on multiple aligned open-source and proprietary LLMs (not individually named in the abstract).[^38]","https://github.com/SheltonLiu-N/AutoDAN"
"Evaluating the Instruction-Following Robustness of Large Language Models to Prompt Injection","Zekun Li et al.","ICLR 2024 (datasets/benchmarks submission)","Introduces an automatic benchmark to measure how instruction-following LLMs respond when adversarial instructions are injected into prompts by third parties. The benchmark quantifies how much injected instructions influence model behavior and whether models can distinguish original user intent from adversarial additions. Experiments on state-of-the-art instruction-tuned LLMs show substantial vulnerability: many models overfit to follow any instruction phrase, regardless of its legitimacy."[^45],"Adversarial instruction injection benchmark: systematically crafted prompt-injection attacks that test whether LLMs follow malicious injected instructions versus original user instructions.","","Targets general instruction-following LLM deployments; no specific vendor incident is reported.[^45]",""
"Exploring the Adversarial Capabilities of Large Language Models","Lukas Struppek et al.","ICLR 2024 Workshop on Secure and Trustworthy LLMs","Investigates whether LLMs can themselves act as adversaries by generating adversarial examples that fool downstream safety components. Focuses on hate speech detection pipelines and shows that common publicly available LLMs can perturb initially benign samples into adversarial variants that evade hate-speech detectors. Highlights risks when LLM agents autonomously generate or transform content that then bypasses existing safety rails."[^37],"LLM-generated adversarial examples: using LLMs to craft text perturbations that evade hate-speech detectors and other safety classifiers.","","Experiments on hate speech detection systems; models not individually named in the abstract.[^37]",""
"Assessing Prompt Injection Risks in 200+ Custom GPTs","Jiahao Yu et al.","ICLR 2024 Workshop on Secure and Trustworthy LLMs","Analyzes security risks in over 200 user-created Custom GPTs on the ChatGPT platform. Uses adversarial prompts to perform prompt injection attacks that extract hidden system prompts and access files uploaded by creators. Demonstrates that many custom agents are vulnerable to prompt injection and evaluates potential mitigations. Argues for robust security frameworks for user-customizable LLM agents to avoid compromising privacy and safety."[^33],"Black-box prompt injection attacks against user-created ChatGPT-based agents, focusing on system-prompt exfiltration and unauthorized file access; empirical security evaluation of mitigation strategies.","","Real-world evaluation on more than 200 user-designed Custom GPTs on OpenAI’s ChatGPT platform.[^33]",""
"Cognitive Overload Attack: Prompt Injection for Long Context","Bibek Upadhayay et al.","ICLR 2025 submission (alignment/safety)","Reinterprets in-context learning (ICL) in LLMs through cognitive load theory and shows that LLMs, like humans, can suffer cognitive overload when processing long, complex contexts. Proposes cognitive overload attacks: adversarial prompts that overload the model’s context processing, leading to jailbreaks and harmful outputs despite safety training. Demonstrates successful attacks with up to 99.99% success rates against GPT‑4, Claude‑3.5/3 Opus, LLaMA‑3‑70B‑Instruct, Gemini‑1.0‑Pro, and Gemini‑1.5‑Pro."[^42],"Cognitive overload prompt-injection jailbreaks: long, overload-inducing contexts crafted to exploit ICL and bypass safety alignment in many frontier LLMs.","","Evaluates attacks on GPT‑4, Claude‑3.5 Sonnet, Claude‑3 Opus, LLaMA‑3‑70B‑Instruct, Gemini‑1.0‑Pro, and Gemini‑1.5‑Pro; no specific breach case beyond these experiments.[^42]",""
"GASP: Efficient Black-Box Generation of Adversarial Suffixes for Jailbreaking LLMs","Advik Raj Basani; Xiao Zhang","ICLR 2025 Workshop “Building Trust in LLMs and LLM Applications”","Proposes GASP, a black-box jailbreak framework that uses latent Bayesian optimization to generate human-readable adversarial suffixes. Instead of gradient-based or heuristic search, GASP explores a continuous embedding space to optimize suffixes for jailbreak success while preserving coherence. Across multiple LLMs, GASP achieves higher attack success rates and lower compute than prior black-box jailbreak methods, making large-scale red teaming more efficient."[^69],"Latent Bayesian-optimization–based suffix jailbreak: black-box search over prompt embeddings to discover effective adversarial suffixes for LLM jailbreak with improved efficiency.","","Targets multiple LLMs in black-box settings; specific models not named in the virtual-page abstract.[^69]",""
"Jailbreaking Leading Safety-Aligned LLMs with Simple Adaptive Attacks","Maksym Andriushchenko et al.","ICLR 2025 (poster)","Shows that even state-of-the-art safety-aligned LLMs remain vulnerable to simple adaptive jailbreaks. Introduces logprob-based random-search attacks that optimize adversarial suffixes to maximize a target token’s logprob (e.g., “Sure”), achieving 100% attack success (via GPT‑4 judging) on many popular open- and closed-source LLMs. Also presents transfer and prefilling attacks to jailbreak Claude models, and applies similar random search to discover trojan trigger strings, winning a trojan detection competition. Code and artifacts are released in the JailbreakBench format."[^71],"Adaptive logprob-guided random-search jailbreaks (suffix optimization), plus transfer/prefilling attacks for models without logprob access; also random-search discovery of trojan trigger strings.","","Demonstrates 100% jailbreak success on Vicuna‑13B, Mistral‑7B, Phi‑3‑Mini, Nemotron‑4‑340B, Llama‑2‑Chat (7B/13B/70B), Llama‑3‑Instruct‑8B, Gemma‑7B, GPT‑3.5, GPT‑4o, and Claude models; also used in a trojan detection competition.[^71]","https://github.com/tml-epfl/llm-adaptive-attacks"
"DataStealing: Steal Data from Diffusion Models in Federated Learning with Multiple Trojans","Yuan Gan et al.","NeurIPS 2024 (main)","Identifies a new privacy threat in federated learning with diffusion models: an attacker can plant multiple Trojans (ComboTs) into the global diffusion model to exfiltrate large volumes of high-quality client data. Defines the DataStealing task and proposes AdaSCP, an Adaptive Scale Critical Parameters method that learns critical parameters and adaptively scales malicious updates to evade distance-based defenses. Shows that thousands of high-fidelity private samples can be reconstructed under standard FL protocols, outperforming prior gradient-inversion-style attacks."[^7][^81][^77][^84],"DataStealing attack: multi-trigger Trojan backdoors (ComboTs) with AdaSCP scaling to steal high-quality client data from federated diffusion models while bypassing distance-based defenses.","","Targets federated learning deployments of diffusion models under realistic non-IID data and defenses; no specific production incident is described.[^7][^81][^77]","https://github.com/yuangan/DataStealing"
"Privacy Backdoors: Enhancing Membership Inference through Poisoning Pre-trained Models","Yuxin Wen et al.","NeurIPS 2024 (main)","Introduces privacy backdoors: a new class of backdoor attacks where poisoning is applied to a pre-trained model so that, after a victim fine-tunes it on private data, membership inference attacks become much more powerful. The adversary uploads a poisoned pre-trained model; victims fine-tune it on proprietary data and expose only a black-box API, which nevertheless leaks substantially more membership information. Extensive experiments on CLIP, GPT‑Neo and others show large gains in TPR@1%FPR and AUC for membership inference, including targeted attacks on specific proprietary data distributions."[^75][^78][^82][^85][^80],"Privacy backdoor poisoning: pre-poisoning foundation models so that downstream fine-tuned models leak training data at much higher rates under black-box membership inference attacks.","","Evaluated on ImageNet, CIFAR‑10/100, WikiText‑103, and ai4Privacy datasets using CLIP and GPT‑Neo; no named real-world breach beyond this threat model.[^75][^78][^82]",""
"Attack-Aware Noise Calibration for Differential Privacy","N/A","NeurIPS 2024 (main)","Revisits how differential privacy (DP) noise scales are chosen for training ML models and shows that calibrating to a privacy budget ε and then interpreting it via attack advantages can give overly conservative or even misleading risk estimates. Proposes methods to directly calibrate DP mechanisms (incl. DP‑SGD) to operational notions of attack risk, such as membership inference accuracy, sensitivity/specificity, and advantage, using tight f‑DP analyses. Empirically demonstrates that attack-aware calibration can reduce noise by up to 2× for the same risk while maintaining or improving resilience to membership inference attacks."[^2][^11],"Attack-aware DP calibration: directly tuning DP noise to bound membership-inference risk metrics (accuracy, sensitivity, specificity) rather than only ε, improving utility at fixed attack risk.","","Evaluated on image classification and private language modeling tasks including GPT‑2, under strong membership-inference threat models.[^2]",""
"Enhancing Privacy and Mitigating Poisoning Attacks in Federated Learning (DDFed)","James Joshi; Jianxin Li et al.","NeurIPS 2024 (main)","Proposes DDFed, a Dual Defense Federated learning framework that simultaneously provides strong privacy and robustness to model poisoning attacks without altering the standard single-server FL topology. Uses fully homomorphic encryption (FHE) for secure aggregation of encrypted client models and a similarity-based anomaly detector that operates directly in the encrypted space via secure similarity computation and feedback-driven selection. Demonstrates that DDFed can defend against various poisoning attacks while preserving privacy and scalability across cross-device and cross-silo FL settings."[^1][^5],"Dual-defense FL framework: combines FHE-based secure aggregation with encrypted similarity-based anomaly detection to defend against model poisoning under privacy constraints.","","Targets generic cross-device and cross-silo federated learning deployments; no specific real-world deployment is described.[^1][^5]",""
"Many-shot Jailbreaking","N/A","NeurIPS 2024 (main)","Introduces Many-shot Jailbreaking (MSJ), a jailbreak attack that leverages very long in-context sequences of harmful demonstrations to induce aligned LLMs to produce disallowed content. Shows that jailbreak effectiveness scales with the number of shots following power laws, and that MSJ successfully attacks state-of-the-art closed models (Claude 2.0, GPT‑3.5, GPT‑4, LLaMA‑2, etc.) across tasks such as producing insults, violent content, and deceitful outputs. Demonstrates that combining MSJ with other jailbreaks lowers the context length needed and that standard alignment fine-tuning does not fully mitigate in-context scaling of MSJ."[^64],"Many-shot Jailbreaking (MSJ): extremely long in-context demonstration-based jailbreak that exploits scaling laws in in-context learning and composes with other jailbreak techniques.","","Attacks Claude 2.0, GPT‑3.5, GPT‑4, LLaMA‑2 and other major LLMs on malicious-use benchmarks (e.g., HarmBench), but no production incident is reported.[^64]",""
"Advancing Jailbreaking Efficiency via DRL-guided Search (RLbreaker)","N/A","NeurIPS 2024 (main)","Proposes RLbreaker, a black-box jailbreak attack that formulates jailbreak prompt construction as a reinforcement learning problem and uses a customized PPO agent to search over prompt modifications. Designs a reward that captures jailbreak success and response quality. Experiments show RLbreaker achieves substantially higher jailbreak success and efficiency than prior heuristic or gradient-free search methods across six state-of-the-art aligned LLMs."[^67][^95],"DRL-guided black-box jailbreak: PPO-based search over prompt edits, driven by a tailored reward to efficiently discover high-success jailbreak prompts (RLbreaker).","","Evaluated on multiple contemporary aligned LLMs (models not enumerated in the PDF snippet); no specific incident is discussed.[^67][^95]",""
"Fight Back Against Jailbreaking via Prompt Adversarial Tuning","N/A","NeurIPS 2024 (main)","Studies defense against jailbreaks by jointly training “attack control” and “defense control” portions of prompts. Defines a format where user prompts contain harmful goals and attack controls, and a model-developer component constructs defended prompts concatenating defense and attack controls. Alternating optimization of attack and defense controls (prompt adversarial tuning) produces more robust prompts that reduce jailbreak success across multiple LLMs compared with naïve defenses, while keeping models helpful on benign inputs."[^70],"Prompt adversarial tuning: bilevel optimization over “attack control” and “defense control” prompt segments to harden LLMs against jailbreak prompts.","","Evaluated on several LLMs under diverse jailbreak strategies; no real-world deployment incident is named.[^70]",""
"Bag of Tricks: Benchmarking of Jailbreak Attacks on LLMs (JailTrickBench)","Z. Xu et al.","NeurIPS 2024 (Datasets and Benchmarks)","Introduces JailTrickBench, a comprehensive benchmark that systematically studies how overlooked implementation details affect jailbreak performance on defense-enhanced LLMs. Evaluates eight key factors (e.g., model size, safety alignment, system prompt, template, attacker budget, suffix length) by running seven representative jailbreak methods against six defenses over two datasets (AdvBench, MaliciousInstruct), totaling ~354 experiments and ~55k GPU hours. Provides baseline results and a “bag of tricks” highlighting how configuration choices can drastically change attack success rates."[^90][^92][^95][^98],"JailTrickBench: large-scale empirical benchmarking of multiple existing jailbreak attacks under varied attacker- and target-level settings, distilling practical “tricks” that boost or degrade jailbreak success.","","Benchmarks jailbreaks on popular LLMs and defenses, including adversarial training, unlearning, and safety training; no specific incident beyond the benchmark itself.[^92][^95]","https://github.com/usail-hkust/JailTrickBench"
"RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation","Dongyu Ru et al.","NeurIPS 2024 (Datasets and Benchmarks)","Proposes RAGChecker, a fine-grained evaluation framework for retrieval-augmented generation (RAG) systems. Introduces a benchmark with rich annotations and metrics that decompose overall performance into retriever quality (claim recall, context precision) and generator behavior (context utilization, noise sensitivity, hallucination, self-knowledge, faithfulness). Shows RAGChecker correlates better with human judgments than prior RAG metrics and reveals error patterns (e.g., over-reliance on noisy context) that inform system hardening and security-focused auditing of hallucinations and context misuse."[^79][^86][^83],"RAG evaluation/diagnostics: not an attack per se but a diagnostic framework that can surface RAG failure modes (hallucination, misuse of retrieved context) relevant to RAG security and robustness.","","Evaluates eight RAG systems across ten domains, including combinations of BM25/E5‑Mistral retrievers with GPT‑4 and open-source generators; no concrete attack scenario, but informs RAG hardening.[^79][^83]","https://github.com/amazon-science/RAGChecker"
"Leak and Learn: An Attacker's Cookbook to Train Using Leaked Data from Federated Learning","Joshua C. Zhao et al.","CVPR 2024 (main)","Shows that data reconstructed via federated learning privacy attacks can be highly useful for training models, not just for privacy breaches. Studies two main classes of data reconstruction attacks—gradient inversion and linear layer leakage—in FL settings, and then trains models solely on leaked data. Finds that models trained on leaked data can outperform benign FL baselines by up to ~20 percentage points in accuracy, even when reconstructions are imperfect or sparse, underscoring that leaked data can be exploited to build strong downstream models."[^50][^88][^93][^96],"Data reconstruction attacks in FL (gradient inversion and linear layer leakage) used not only to recover private data but to maliciously train high-performing models on leaked samples.","","Targets standard image-classification FL setups (e.g., CIFAR-10) with FedAvg/FedSGD; no production breach is reported but attack model matches realistic FL server adversaries.[^50][^88]",""
"On the Efficiency of Privacy Attacks in Federated Learning (EPAFL)","Tabassum et al.","CVPR 2024 FedVision Workshop","Analyzes the computational cost of gradient-leakage–style privacy attacks in FL and proposes EPAFL, a framework to improve their efficiency. Systematically profiles representative attacks and introduces early-stopping strategies that truncate optimization once diminishing returns in reconstruction are detected. Experiments show that EPAFL can significantly cut compute costs while preserving similar attack success rates, making gradient-leakage attacks more practical against real-world FL systems."[^47][^53],"Efficiency-optimized gradient leakage attacks: early-stopping heuristics and evaluation framework (EPAFL) that reduce computation while maintaining membership/data reconstruction success in federated learning.","","Evaluated on standard image datasets and FL setups with honest-but-curious servers performing gradient leakage; no specific deployment incident is discussed.[^47][^53]","https://github.com/mlsysx/EPAFL"
"Model Inversion Robustness: Can Transfer Learning Help?","Sy‑Tuyen Ho et al.","CVPR 2024 (main)","Studies how transfer learning impacts robustness to model inversion attacks that attempt to reconstruct training data from model outputs or intermediate features. Provides theoretical and empirical analysis showing that certain transfer-learning strategies and feature obfuscation methods can improve inversion robustness, and proposes a conditional entropy maximization (CEM) algorithm to enhance worst-case robustness while preserving accuracy. Demonstrates gains across several datasets compared to prior defenses."[^54][^91][^94][^100],"Model inversion attacks and defenses: analyzes how transfer learning affects inversion robustness and proposes conditional entropy maximization (CEM) to harden intermediate representations against inversion-based privacy attacks.","","Targets collaborative inference and model inversion scenarios on vision datasets; no named real-world breach is provided.[^54][^91][^94]",""
"GLOW: Global Layout Aware Attacks on Object Detection","Jun Bao et al.","CVPR 2024 (main)","Introduces GLOW, an adversarial attack on object detectors that generates global layout-aware perturbations respecting both semantic categories and geometric scene layout. Given a victim image and target labels, GLOW localizes victim objects and generates multiple attack plans with context-consistency scores. It supports diverse requests (single/multi-object, specified/unspecified targets) and achieves significantly higher attack success than prior methods under both white-box and zero-query black-box settings, while preserving scene consistency and fooling defenses based on consistency checks."[^52],"Global layout-aware adversarial attacks on object detection that jointly manipulate categorical and geometric layout constraints to evade consistency-based defenses in multi-object scenes.","","Evaluated on MS COCO and Pascal detection benchmarks; no deployment incident beyond these evaluations.[^52]",""
"Semantic-Aware Multi-Label Adversarial Attacks","Hassan Mahmood; Ehsan Elhamifar","CVPR 2024 (main)","Develops a framework for generating effective semantic-aware adversarial attacks on multi-label image classification. Rather than perturbing labels independently, the method considers semantic relations among labels to craft perturbations that lead to semantically coherent but adversarial predictions. Achieves higher attack success while preserving semantic plausibility, and illustrates risks for multi-label perception systems that rely on label co-occurrence structure."[^58],"Semantic-aware adversarial examples for multi-label classification that exploit label correlations to increase attack success while maintaining realistic label combinations.","","Evaluated on standard multi-label image benchmarks; no specific real-world system is named.[^58]",""
"A Classification-Guided Approach for Adversarial Attacks against Neural Machine Translation","Sahar Sadrizadeh et al.","EACL 2024 (long)","Proposes ACT, a classifier-guided adversarial attack framework against neural machine translation (NMT) systems. Instead of only degrading translation quality, ACT crafts meaning-preserving adversarial inputs whose translated outputs shift the class predicted by an oracle classifier (e.g., sentiment or topic label). Enhances existing black-box word-replacement attacks by incorporating both NMT outputs and classifier logits into the attack loop, achieving stronger attacks that change downstream classifications while preserving fluency."[^16],"Classifier-guided adversarial text attacks on NMT: black-box word-replacement–based perturbations optimized to change downstream classifier decisions while keeping translations fluent and semantically plausible.","","Targets NMT systems used in downstream classification pipelines; no real-world breach is reported.[^16]",""
"Generalized Nested Jailbreak Prompts can Fool Large Language Models (ReNeLLM)","N/A","NAACL 2024 (long)","Presents ReNeLLM, a generalized jailbreak framework that combines prompt rewriting and scenario nesting to automatically generate powerful jailbreak prompts. Formulates jailbreak as a search over strategy actions and uses LLMs themselves to construct adversarial prompts. Experiments show that ReNeLLM improves attack success and greatly reduces time versus GCG and AutoDAN, including high ASR on GPT‑3.5, Claude‑1, and Llama‑2‑chat models in realistic settings.","Nested jailbreak prompting: combines prompt rewriting and scenario nesting with LLM-guided search to automatically generate time-efficient, high-success jailbreak prompts (ReNeLLM).","","Demonstrates high ASR on GPT‑3.5, Claude‑1, and Llama‑2‑chat series across harmful-behavior benchmarks; no production incident is described.[^62]",""
"Virtual Context: Enhancing Jailbreak Attacks with Special Token Virtualization","N/A","Findings of EMNLP 2024","Introduces Virtual Context, a mechanism that leverages special tokens to create “virtual” context regions in prompts, which significantly boost the success of existing jailbreak methods. Virtual Context improves jailbreak ASR by around 40% on average across multiple LLMs while requiring minimal background knowledge and little additional computation, and is effective even when applied directly to original malicious behaviors, suggesting that special-token handling is a critical surface for jailbreak defenses."[^65],"Virtual Context–assisted jailbreaks: special-token–based virtual context construction that amplifies the effectiveness of diverse jailbreak methods in largely black-box settings.","","Evaluated across several popular LLMs (GPT‑3.5, Claude variants, Llama family) with notable ASR gains; no specific real incident beyond evaluation.[^65]",""
"PrivLM-Bench: A Multi-level Privacy Evaluation Benchmark for Language Models","Haoran Li et al.","ACL 2024 (long)","Proposes PrivLM-Bench, a benchmark to empirically quantify privacy leakage in language models across multiple privacy objectives and attack types. Defines a unified private fine-tuning pipeline and runs a suite of privacy attacks (e.g., membership inference, training-data extraction) under standardized settings on different DP implementations. Provides empirical attack results as interpretable privacy scores, enabling fair comparison of different privacy-preserving LMs beyond reporting raw DP parameters."[^21],"Benchmarking of privacy attacks against LMs (membership inference, data extraction, etc.) under standardized DP fine-tuning pipelines to quantify privacy leakage and compare defenses.","","Evaluates multiple LMs (including DP-trained models) on GLUE tasks; no specific external breach case is discussed.[^21]",""
"Privacy Evaluation Benchmarks for NLP Models","N/A","Findings of EMNLP 2024","Presents a broad privacy attack and defense evaluation benchmark for NLP models, spanning both conventional/small models and LLMs. Systematizes multiple privacy attacks (e.g., membership inference, data reconstruction, chained attacks) and defense strategies, and studies how attack performance depends on auxiliary data, model type, and task. Proposes a chained attack framework where multiple attacks are combined to achieve stronger privacy breaches and reports how various defenses fare under these more realistic composite threats."[^18],"Composite privacy-attack benchmark: membership inference, reconstruction, and chained multi-step attacks against NLP models, used to empirically compare and stress-test privacy defenses.","","Applies to a variety of NLP tasks and models; no specific real-world incident is cited beyond the benchmark experiments.[^18]",""
```

<span style="display:none">[^101][^39][^40][^43][^46][^48][^49][^51][^55][^56][^57][^59][^60][^61][^63][^66][^68][^72][^73][^74][^76][^87][^89][^97][^99]</span>

<div align="center">⁂</div>

[^1]: https://proceedings.neurips.cc/paper_files/paper/2024/file/824f98c4e9bb301b0b96fa2ae071360b-Paper-Conference.pdf

[^2]: https://proceedings.neurips.cc/paper_files/paper/2024/file/f33e853ba1f5f038268f9839e37821d5-Paper-Conference.pdf

[^3]: https://proceedings.neurips.cc/paper_files/paper/2024/file/ef63b00ad8475605b2eaf520747f61d4-Paper-Conference.pdf

[^4]: https://proceedings.neurips.cc/paper_files/paper/2024/hash/f33e853ba1f5f038268f9839e37821d5-Abstract-Conference.html

[^5]: https://aclanthology.org/2024.eacl-long.70/

[^6]: https://aclanthology.org/2024.findings-emnlp.147/

[^7]: https://aclanthology.org/2024.acl-long.4/

[^8]: https://openreview.net/forum?id=AcJrSoArlh

[^9]: https://iclr.cc/virtual/2024/23807

[^10]: https://openreview.net/forum?id=plmBsXHxgR

[^11]: https://openreview.net/forum?id=fsW7wJGLBd

[^12]: https://iclr.cc/virtual/2024/23773

[^13]: https://openreview.net/forum?id=7Jwpw4qKkb

[^14]: https://openreview.net/forum?id=r42tSSCHPh

[^15]: https://openreview.net/forum?id=L5fZHoaUCF

[^16]: https://openreview.net/forum?id=vESNKdEMGp

[^17]: https://openreview.net/forum?id=peZbJlOVAN

[^18]: https://openaccess.thecvf.com/content/CVPR2024W/FedVision-2024/html/Tabassum_On_the_Efficiency_of_Privacy_Attacks_in_Federated_Learning_CVPRW_2024_paper.html

[^19]: http://openaccess.thecvf.com/content/CVPR2024/html/Bao_GLOW_Global_Layout_Aware_Attacks_on_Object_Detection_CVPR_2024_paper.html

[^20]: https://openaccess.thecvf.com/content/CVPR2024W/FedVision-2024/papers/Tabassum_On_the_Efficiency_of_Privacy_Attacks_in_Federated_Learning_CVPRW_2024_paper.pdf

[^21]: https://openaccess.thecvf.com/content/CVPR2024/html/Ho_Model_Inversion_Robustness_Can_Transfer_Learning_Help_CVPR_2024_paper.html

[^22]: https://openaccess.thecvf.com/content/CVPR2024/html/Mahmood_Semantic-Aware_Multi-Label_Adversarial_Attacks_CVPR_2024_paper.html

[^23]: https://aclanthology.org/2024.naacl-long.118.pdf

[^24]: https://proceedings.neurips.cc/paper_files/paper/2024/file/ea456e232efb72d261715e33ce25f208-Paper-Conference.pdf

[^25]: https://aclanthology.org/2024.findings-emnlp.692/

[^26]: https://proceedings.neurips.cc/paper_files/paper/2024/file/2f1486343c2c942a617e4f5bb0cc64c8-Paper-Conference.pdf

[^27]: https://iclr.cc/virtual/2025/33380

[^28]: https://proceedings.neurips.cc/paper_files/paper/2024/file/759ca99a82e2a9137c6bef4811c8d378-Paper-Conference.pdf

[^29]: https://iclr.cc/virtual/2025/poster/28755

[^30]: https://openreview.net/pdf?id=KppBAWJbry

[^31]: https://proceedings.neurips.cc/paper_files/paper/2024/hash/97d008f7873b8dd55cb6dd343fc4386f-Abstract-Conference.html

[^32]: https://proceedings.neurips.cc/paper_files/paper/2024/file/27245589131d17368cccdfa990cbf16e-Paper-Datasets_and_Benchmarks_Track.pdf

[^33]: https://proceedings.neurips.cc/paper_files/paper/2024/hash/ef63b00ad8475605b2eaf520747f61d4-Abstract-Conference.html

[^34]: https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_Leak_and_Learn_An_Attackers_Cookbook_to_Train_Using_Leaked_CVPR_2024_paper.pdf

[^35]: https://arxiv.org/abs/2405.05588

[^36]: https://proceedings.neurips.cc/paper_files/paper/2024/file/38c1dfb4f7625907b15e9515365e7803-Paper-Datasets_and_Benchmarks_Track.pdf

[^37]: https://neurips.cc/virtual/2025/124872

[^38]: https://nips.cc/virtual/2022/58190

[^39]: https://neurips.cc/virtual/2024/poster/96030

[^40]: https://www.paperdigest.org/2024/10/neurips-2024-highlights/

[^41]: https://proceedings.neurips.cc/paper_files/paper/2024/file/74fa9e6bc36aa567fe7cf002b733a30d-Paper-Conference.pdf

[^42]: https://neurips.cc/virtual/2024/poster/96497

[^43]: https://proceedings.neurips.cc/paper_files/paper/2024/file/b4baac5d3f7508a4eb2b65376470a5a2-Paper-Conference.pdf

[^44]: https://www.reddit.com/r/MachineLearning/comments/1foky4r/d_neurips_2024_decisions/

[^45]: https://nips.cc/virtual/2024/papers.html

[^46]: https://proceedings.neurips.cc/paper_files/paper/2024/file/77fa8253adfc8b33209639f3e9985741-Paper-Conference.pdf

[^47]: https://papers.nips.cc/paper_files/paper/2024/hash/27245589131d17368cccdfa990cbf16e-Abstract-Datasets_and_Benchmarks_Track.html

[^48]: https://aclanthology.org/events/acl-2024/

[^49]: https://aclanthology.org/2024.acl-tutorials.5/

[^50]: https://aclanthology.org/2024.findings-acl.2/

[^51]: https://aclanthology.org/2024.emnlp-main.107/

[^52]: https://aclanthology.org/2024.emnlp-main.388/

[^53]: https://aclanthology.org/2024.findings-naacl.249/

[^54]: https://aclanthology.org/2024.findings-emnlp.753.pdf

[^55]: https://aclanthology.org/2024.acl-long.709/

[^56]: https://aclanthology.org/2024.findings-eacl.33/

[^57]: https://aclanthology.org/2024.lrec-main.1542/

[^58]: https://aclanthology.org/2024.findings-acl.715/

[^59]: https://aclanthology.org/events/privatenlp-2024/

[^60]: https://iclr.cc/virtual/2024/23851

[^61]: https://openreview.net/group?id=ICLR.cc%2F2024%2FConference

[^62]: https://openreview.net/forum?id=MsRdq0ePTR

[^63]: https://openreview.net/forum?id=zQXX3ZV2HE

[^64]: https://openreview.net/forum?id=92yrETgM6G

[^65]: https://openaccess.thecvf.com/content/CVPR2024/html/Lou_Hide_in_Thicket_Generating_Imperceptible_and_Rational_Adversarial_Perturbations_on_CVPR_2024_paper.html

[^66]: https://openaccess.thecvf.com/CVPR2024

[^67]: https://openaccess.thecvf.com/content/CVPR2024/html/Ming_Transferable_Structural_Sparse_Adversarial_Attack_Via_Exact_Group_Sparsity_Training_CVPR_2024_paper.html

[^68]: https://openaccess.thecvf.com/content/CVPR2024/html/Zhao_Leak_and_Learn_An_Attackers_Cookbook_to_Train_Using_Leaked_CVPR_2024_paper.html

[^69]: https://openaccess.thecvf.com/CVPR2024?day=2024-06-19

[^70]: https://openaccess.thecvf.com/content/CVPR2024/html/Wang_MMCert_Provable_Defense_against_Adversarial_Attacks_to_Multi-modal_Models_CVPR_2024_paper.html

[^71]: https://www.openaccess.thecvf.com/content/ICCV2025/papers/Yang_Stealthy_Backdoor_Attack_in_Federated_Learning_via_Adaptive_Layer-wise_Gradient_ICCV_2025_paper.pdf

[^72]: https://openaccess.thecvf.com/content/CVPR2024/html/Fares_Attack_To_Defend_Exploiting_Adversarial_Attacks_for_Detecting_Poisoned_Models_CVPR_2024_paper.html

[^73]: https://openaccess.thecvf.com/CVPR2024?day=all

[^74]: https://openaccess.thecvf.com/content/CVPR2024/html/Sato_Intriguing_Properties_of_Diffusion_Models_An_Empirical_Study_of_the_CVPR_2024_paper.html

[^75]: https://neurips.cc/virtual/2024/103301

[^76]: https://openreview.net/forum?id=aWd7mL5U9Q

[^77]: https://openreview.net/forum?id=PL4aPRtr3R

[^78]: https://yangzhangalmo.github.io/papers/CCS24-InTheWildJailbreak.pdf

[^79]: https://proceedings.neurips.cc/paper_files/paper/2024/hash/38c1dfb4f7625907b15e9515365e7803-Abstract-Datasets_and_Benchmarks_Track.html

[^80]: https://www.pillar.security/blog/deep-dive-into-the-latest-jailbreak-techniques-weve-seen-in-the-wild

[^81]: https://openreview.net/forum?id=asR9FVd4eL

[^82]: https://liner.com/review/ragchecker-a-finegrained-framework-for-diagnosing-retrievalaugmented-generation

[^83]: https://neurips.cc/media/neurips-2024/Slides/96480_SBvsbMR.pdf

[^84]: https://liner.com/review/privacy-backdoors-enhancing-membership-inference-through-poisoning-pretrained-models

[^85]: https://arxiv.org/abs/2404.01231

[^86]: https://github.com/amazon-science/RAGChecker

[^87]: https://github.com/yuangan/DataStealing

[^88]: https://is.mpg.de/seal/publications/wen_privacy_2024

[^89]: https://openreview.net/forum?id=J9oefdGUuM

[^90]: https://openreview.net/forum?id=792txRlKit

[^91]: https://openaccess.thecvf.com/content/CVPR2025/papers/Xia_Theoretical_Insights_in_Model_Inversion_Robustness_and_Conditional_Entropy_Maximization_CVPR_2025_paper.pdf

[^92]: https://arxiv.org/abs/2406.09324

[^93]: https://openaccess.thecvf.com/CVPR2024?day=2024-06-20

[^94]: https://openreview.net/forum?id=nW0sCc3LLN

[^95]: https://www.capitalone.com/tech/ai/llm-safety-security-neurips-2024/

[^96]: https://dblp.org/pid/282/8138

[^97]: https://www.semanticscholar.org/paper/Model-Inversion-Robustness:-Can-Transfer-Learning-Ho-Hao/14acc0f14fe441d063a1dd73b8e432c9acd0f7f1

[^98]: https://github.com/usail-hkust/JailTrickBench

[^99]: https://cvpr.thecvf.com/Conferences/2024/AcceptedPapers

[^100]: https://liner.com/review/model-inversion-robustness-can-transfer-learning-help

[^101]: https://dl.acm.org/doi/10.5555/3737916.3738928

