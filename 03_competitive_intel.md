# Competitive Intelligence Report: AI and RAN Strategies in the Japanese Telecom Market

**To:** Strategic Planning / Executive Team
**From:** Competitive Intelligence Analyst 
**Subject:** Competitor AI/RAN Strategies & SoftBank’s Market Differentiation
**Date:** March 14, 2026

---

### 1. Executive Summary
The telecommunications industry is undergoing a structural paradigm shift, moving from static data transport to AI-native computing infrastructure [1, 2]. In Japan, the top three carriers—SoftBank, NTT DOCOMO, and KDDI—are aggressively pursuing AI and Radio Access Network (RAN) advancements to reduce costs, optimize networks, and generate new revenue streams. While KDDI focuses on enterprise AI platforms and DOCOMO explores CPU-based network computing, SoftBank differentiates itself by fundamentally transforming its network into a distributed GPU-based "Telco AI Cloud," aiming to become an AI infrastructure provider with a strong focus on edge robotics (Physical AI) and dynamic resource monetization [2, 3]. 

---

### 2. Primary Competitor Strategies (Japan)

#### **NTT DOCOMO**
NTT DOCOMO is pursuing an "AI-Centric Network" strategy, focusing heavily on automation, autonomous network operations, and integrated computing resources [4]. 
*   **"In-Network Computing" via CPUs:** DOCOMO recently demonstrated running AI applications directly on general-purpose CPU resources within its commercial vRAN network [5]. By proving that a "certain level" of AI processing can run in parallel with network processing on CPUs, DOCOMO aims to optimize network operational costs without relying exclusively on dedicated high-performance accelerators (like GPUs) [6, 7].
*   **6G & Global Partnerships:** DOCOMO is a major player in 6G development, successfully doubling 6G throughput in AI trials [8] and testing Nokia's GPU-accelerated AI-RAN platform [9]. They are also advancing 6G field trials using terahertz spectrum [10].

#### **KDDI (au)**
KDDI's AI strategy is deeply integrated into enterprise digital transformation (DX) and urban development, largely avoiding the deep infrastructure overhaul seen in SoftBank’s AI-RAN.
*   **WAKONX Platform:** KDDI's AI strategy centers on "WAKONX," an AI-era business platform structured across network, data, and vertical layers to provide industry-specific solutions [11]. 
*   **Smart Space & Robotics:** KDDI leverages AI and robotics for "Smart Space Design" to optimize offices and commercial facilities (e.g., Takanawa Gateway City), deploying AI cameras and autonomous delivery robots [12, 13].
*   **Japanese LLM Development:** KDDI acquired Elyza, a University of Tokyo startup, to develop and fine-tune proprietary Japanese Large Language Models (LLMs) for enterprise use [14].
*   **Infrastructure Investment:** KDDI is investing heavily in AI infrastructure, including the Osaka Sakai AI data center equipped with HPE and NVIDIA technology [15], and expanding its data clean rooms for secure corporate data sharing [16].

---

### 3. Global AI-RAN Context
The global shift toward AI-RAN is gaining momentum, validated by major international operators:
*   **T-Mobile (USA):** T-Mobile has embraced the AI-RAN model, operating an AI-RAN Innovation Center in Seattle with Nokia and NVIDIA [17]. They already utilize AI in their 5G network for self-organizing disaster recovery and "service-aware RAN" (yielding 40% efficiency gains) [18, 19], and plan to use their dense grid of 85,000 cell sites for distributed AI edge inference [20].
*   **SK Telecom (South Korea):** SKT recently released its "ATHENA" 6G white paper, advocating for an AI-native RAN that completely decouples hardware and software [21, 22]. SKT emphasizes using xPU-based COTS (commercial off-the-shelf) servers to simultaneously support communication and AI services [23, 24].

---

### 4. SoftBank’s Approach & Key Differentiators

SoftBank is shifting its identity from a traditional telecom carrier to an **AI infrastructure provider** via its "Telco AI Cloud" vision [3, 25]. SoftBank's approach differentiates from DOCOMO and KDDI in several critical ways:

**A. GPU-Centric Shared Infrastructure (AITRAS)**
Unlike DOCOMO, which is experimenting with CPU-based vRAN to save costs [6], SoftBank is heavily invested in NVIDIA GPU-accelerated platforms [26]. Its proprietary "AITRAS" AI-RAN solution integrates RAN signal processing and AI applications on the same GPU-based hardware platform [27]. SoftBank treats RAN control simply as another AI application running on a unified compute pool [28].

**B. Dynamic Resource Monetization (GPUaaS)**
SoftBank's most distinct commercial differentiator is its plan to turn base stations from cost centers into revenue engines. Mobile network traffic fluctuates; when RAN processing demand drops, the "AITRAS Orchestrator" dynamically reallocates the surplus GPU compute to external third-party AI workloads [29-31]. This edge "GPU-as-a-Service" allows SoftBank to monetize idle network capacity, fundamentally changing telecom economics [32, 33]. To drive ecosystem adoption, SoftBank recently open-sourced the Dynamic Scoring Framework that powers this orchestration [34, 35].

**C. Hyper-Focus on "Physical AI"**
While KDDI focuses on smart city integrations [13], SoftBank is building infrastructure specifically for "Physical AI"—the convergence of AI and robotics. Recognizing that robots have limited onboard computing power, SoftBank uses its AI-RAN Multi-access Edge Computing (MEC) to perform heavy AI processing (like Vision-Language Models) at the network edge [2, 36, 37]. By partnering with heavyweights like Yaskawa Electric and Mitsubishi Heavy Industries, SoftBank is positioning its network as the "central nervous system" required for real-time, low-latency industrial automation [38, 39].

**D. Sovereign AI & "Sarashina"**
SoftBank is aggressively building a vertically integrated "Sovereign AI" stack. This includes building massive regional AI data centers (e.g., in Hokkaido and Osaka) [40, 41] and developing its own 460-billion parameter Japanese LLM, "Sarashina" [42]. Unlike KDDI, which partners for LLM development [14], SoftBank is pushing for total technological sovereignty, ensuring data is kept within Japan to cater to high-security public sector and enterprise needs [43].

### 5. Conclusion
SoftBank's strategy is the most radical among its domestic peers. While KDDI integrates AI as a value-add for enterprise services [11, 44] and DOCOMO seeks cost-efficient vRAN optimization via CPUs [5], SoftBank is leveraging NVIDIA partnerships to architect a highly disruptive, GPU-accelerated distributed network [26, 27]. By solving the compute constraints of robotics via the edge (Physical AI) [2] and creating a multi-tenant marketplace for idle base-station compute [33, 45], SoftBank is positioning itself to capture fundamentally new value pools in the 6G and AI era.
