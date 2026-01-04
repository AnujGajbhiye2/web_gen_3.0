# Web-Gen 3.0: AI-Powered Multi-Agent Web Template Generator

## 📋 Overview

**Web-Gen 3.0** is an advanced AI-powered multi-agent system that automates the complete lifecycle of creating premium Next.js/React templates for marketplaces like ThemeForest. The system orchestrates specialized AI agents across multiple departments (Executive, Design, Engineering, QA, SEO, Marketing, Research) to research, design, engineer, and audit web templates with enterprise-grade quality.

Built on **CrewAI** and powered by **Google Gemini 2.0 Flash**, the system follows a strict hierarchical workflow ensuring quality at every stage.

---

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    MAIN ENTRY POINT                         │
│                      (main.py)                              │
│              Command Center & Orchestrator                  │
└───────────────────────┬─────────────────────────────────────┘
                        │
        ┌───────────────┴───────────────┐
        │                             │
   ┌────▼────┐                  ┌────▼────┐
   │ Phase 1 │                  │ Phase 2 │
   │Blueprint│                  │  Audit  │
   │Generation│                 │ & Repair│
   └────┬────┘                  └────┬────┘
        │                             │
        │                             │
   ┌────▼─────────────────────────────▼────┐
   │         CrewAI Orchestration          │
   │    (Sequential Task Processing)       │
   └────┬──────────────────────────────────┘
        │
   ┌────▼──────────────────────────────────┐
   │      Department-Based Agent System     │
   │  (Executive, Design, Engineering, QA,  │
   │   SEO, Marketing, Research)            │
   └───────────────────────────────────────┘
```

### Organizational Structure

The system is organized into **7 specialized departments**, each with specific agents and responsibilities:

1. **Executive Department** - Strategic oversight and final approval
2. **Design Department** - Research, strategy, wireframing, and visual design
3. **Engineering Department** - Technical architecture and implementation
4. **QA Department** - Quality assurance, testing, and compliance
5. **SEO Department** - Search engine optimization
6. **Marketing Department** - Content and marketplace copy
7. **Research Department** - Data collection and analysis

---

## 👥 Agent Directory

### 🎯 Executive Department

#### **Director of Operations** (`departments/executive/director.py`)
- **Role**: Chief Operating Officer (COO)
- **Responsibilities**:
  - Orchestrates the entire theme creation lifecycle
  - Enforces strict hierarchy: Design → Engineering → QA
  - Reviews and approves/rejects deliverables
  - Issues GO/NO-GO decisions based on quality scores
  - Manages feedback loops for revisions
- **Decision Criteria**:
  - Design Audit Score < 85: **NO-GO** (with specific feedback)
  - Design Audit Score ≥ 85: **GO** (proceed to Engineering)
- **Tools**: File reading tools for reviewing reports
- **LLM Config**: Strategic model (Temperature: 0.7)

---

### 🎨 Design Department

#### **Design Scraper** (`departments/design/scraper.py`)
- **Role**: Market Research Specialist
- **Responsibilities**:
  - Researches niche markets and competitors
  - Analyzes trending templates and design patterns
  - Reads theme repository data
  - Provides market insights for design decisions
- **Output**: Research Report with competitor analysis

#### **Design Strategist** (`departments/design/strategist.py`)
- **Role**: UX Strategy Architect
- **Responsibilities**:
  - Develops UX strategy and information architecture
  - Creates sitemap and page structure
  - Defines user flows and navigation patterns
  - Plans App Router structure for Next.js 15
- **Output**: Strategy Document with sitemap

#### **Design Wireframer** (`departments/design/wireframer.py`)
- **Role**: Wireframe Specialist
- **Responsibilities**:
  - Creates ASCII wireframes for all pages
  - Defines component hierarchy
  - Specifies layout structures
  - Documents component relationships
- **Output**: Wireframe specifications

#### **Design Visualizer** (`departments/design/visualizer.py`)
- **Role**: Visual Design Specialist
- **Responsibilities**:
  - Defines color palettes and design tokens
  - Selects typography (fonts, sizes, weights)
  - Creates Tailwind CSS configuration
  - Specifies spacing, shadows, and visual effects
- **Output**: Visual design specifications

#### **Design Critic** (`departments/design/critic.py`)
- **Role**: Design Quality Auditor
- **Responsibilities**:
  - Reviews design completeness and quality
  - Provides design audit scores (0-100)
  - Identifies missing elements or inconsistencies
  - Ensures design is ready for engineering handoff
- **Output**: Design Audit Report with score

#### **Design Lead** (`departments/design/lead.py`)
- **Role**: Head of Design Operations
- **Responsibilities**:
  - Synthesizes all design work into Master Design Document
  - Compiles research, strategy, wireframes, and visual specs
  - Creates the official design handoff document
  - Includes Design Audit Report section
- **Output**: `data/design_handoff.md` (Master Design Document)
- **LLM Config**: Creative model (Temperature: 0.9)

---

### ⚙️ Engineering Department

#### **Engineering Lead** (`departments/engineering/lead.py`)
- **Role**: Principal Software Architect (CTO)
- **Responsibilities**:
  - Translates design into technical architecture
  - Defines Next.js 15 rendering strategy (RSC vs Client Components)
  - Establishes data fetching patterns
  - Specifies state management approach
  - Creates feature-driven folder structure
- **Output**: `data/tech_blueprint.md` (Technical Blueprint)
- **LLM Config**: Technical model (Temperature: 0.3)

#### **Component Architect** (`departments/engineering/architect.py`)
- **Role**: Component Architecture Specialist
- **Responsibilities**:
  - Creates atomic component tree
  - Defines component hierarchy and relationships
  - Specifies component props and interfaces
  - Plans feature folder structure
- **Output**: Component List and Architecture

#### **Architecture Verifier** (`departments/engineering/verifier.py`)
- **Role**: Architecture Auditor
- **Responsibilities**:
  - Audits architecture for "use client" traps
  - Verifies ThemeForest compliance
  - Checks for anti-patterns
  - Ensures best practices are followed
- **Output**: Architecture Audit Report

#### **Stack Configurator** (`departments/engineering/config.py`)
- **Role**: Configuration Specialist
- **Responsibilities**:
  - Generates `package.json` with dependencies
  - Creates `tailwind.config.ts` with design tokens
  - Configures `globals.css` with theme variables
  - Sets up TypeScript configuration
- **Output**: Configuration code blocks

#### **Implementation Lead** (`departments/engineering/implementation.py`)
- **Role**: Master Prompt Generator
- **Responsibilities**:
  - Generates Cursor IDE prompts for implementation
  - Creates 5 sequential prompt files:
    1. `01_setup.md` - Project setup and configuration
    2. `02_atoms.md` - Atomic components
    3. `03_layout.md` - Layout components
    4. `04_features.md` - Feature implementation
    5. `05_polish.md` - Final polish and optimization
  - Formats output as XML for file extraction
- **Output**: XML-formatted prompts in `cursor_prompts/` directory

#### **Documentation Specialist** (`departments/engineering/docs.py`)
- **Role**: Technical Writer (Phase 2)
- **Responsibilities**:
  - Generates README.md for the project
  - Creates customization guides
  - Documents setup instructions
- **Output**: Project documentation

---

### 🔍 QA Department

#### **QA Lead** (`departments/qa/lead.py`)
- **Role**: Quality Assurance Manager
- **Responsibilities**:
  - Coordinates all QA efforts
  - Performs project structure reconnaissance
  - Identifies framework and technology stack
  - Manages overall quality standards
- **Tools**: File listing tools for project scanning
- **Output**: Project Structure Report

#### **Code Auditor** (`departments/qa/code_auditor.py`)
- **Role**: Code Quality Specialist
- **Responsibilities**:
  - Reviews code for quality issues
  - Checks TypeScript strictness (no `any` types)
  - Verifies Tailwind usage (no hardcoded colors)
  - Ensures proper "use client" directives
  - Identifies code smells and anti-patterns
- **Tools**: File reading tools for code inspection
- **Output**: Code Quality Report with Pass/Fail grades

#### **Compliance Officer** (`departments/qa/compliance.py`)
- **Role**: Code Compliance Specialist
- **Responsibilities**:
  - Checks for console.log statements
  - Verifies no API keys in code
  - Ensures TypeScript compliance
  - Validates code standards
- **Output**: Compliance Report

#### **Accessibility Specialist** (`departments/qa/accessibility.py`)
- **Role**: WCAG Compliance Expert
- **Responsibilities**:
  - Audits for WCAG 2.1 AA compliance
  - Checks semantic HTML usage
  - Verifies ARIA attributes
  - Tests keyboard navigation
- **Output**: Accessibility Audit Report

#### **Unit Tester** (`departments/qa/unit.py`)
- **Role**: Unit Testing Specialist
- **Responsibilities**:
  - Generates unit tests for components
  - Creates test files and test cases
  - Ensures code coverage
- **Output**: Unit test files

#### **Integration Tester** (`departments/qa/integration.py`)
- **Role**: Integration Testing Specialist
- **Responsibilities**:
  - Plans integration tests
  - Tests routing and navigation
  - Verifies component interactions
- **Output**: Integration test plan

#### **Technical SEO** (`departments/qa/tech_seo.py`)
- **Role**: Technical SEO Specialist (Phase 2)
- **Responsibilities**:
  - Reviews metadata and meta tags
  - Checks image optimization (next/image)
  - Verifies font loading optimization
  - Ensures semantic HTML structure
- **Tools**: File reading tools
- **Output**: SEO & Performance Audit

---

### 🔎 SEO Department

#### **SEO Strategist** (`departments/seo/strategist.py`)
- **Role**: SEO Strategy Specialist (Phase 1)
- **Responsibilities**:
  - Develops SEO strategy and keyword recommendations
  - Plans meta tag strategies
  - Provides content optimization guidelines
  - Recommends technical SEO best practices
- **Output**: SEO Strategy Document

#### **Technical SEO** (`departments/seo/technical.py`)
- **Role**: Technical SEO Specialist (Phase 2)
- **Responsibilities**:
  - Implements technical SEO optimizations
  - Configures meta tags and Open Graph
  - Sets up Schema.org structured data
  - Optimizes for search engines
- **Output**: Technical SEO Implementation

---

### 📢 Marketing Department

#### **Copywriter** (`departments/marketing/copywriter.py`)
- **Role**: Marketing Copywriter
- **Responsibilities**:
  - Creates ThemeForest item descriptions
  - Writes marketing copy
  - Generates HTML listing content
- **Output**: Marketplace listing content

---

### 🔬 Research Department

#### **Research Collector** (`departments/research/collector.py`)
- **Role**: Data Collection Specialist
- **Responsibilities**:
  - Collects market data
  - Gathers competitive intelligence
  - Analyzes trends and patterns
- **Output**: Research data and insights

---

## 🔄 Workflow Phases

### Phase 1: Research, Design & Engineering Blueprint

**Purpose**: Generate comprehensive instruction sets (Cursor prompts) that can be fed to an external AI builder to create a complete Next.js/React template.

#### Phase 1 Flow Diagram

```
User Input (Project Description)
    ↓
┌─────────────────────────────────────┐
│   DESIGN FEEDBACK LOOP (Max 3x)     │
└─────────────────────────────────────┘
    ↓
[Design Scraper] → Research Report
    ↓
[Design Strategist] → Strategy & Sitemap
    ↓
[Design Lead] → Master Design Document
    ↓
[Director Review] → GO/NO-GO Decision
    ↓
    ├─ NO-GO → Feedback Loop (Retry)
    └─ GO → Continue to Engineering
    ↓
[Engineering Lead] → Technical Blueprint
    ↓
[Component Architect] → Component Tree
    ↓
[Architecture Verifier] → Architecture Audit
    ↓
[Stack Configurator] → Configuration Files
    ↓
[Implementation Lead] → Cursor Prompts (5 files)
    ↓
Output: cursor_prompts/01_setup.md through 05_polish.md
```

#### Phase 1 Task Sequence

1. **t1_research** - Market research (Design Scraper)
2. **t2_strategy** - Sitemap creation (Design Strategist)
3. **t3_design_lead** - Design handoff compilation (Design Lead)
   - Output: `data/design_handoff.md`
4. **Director Review** - GO/NO-GO decision
   - If NO-GO: Feedback loop (max 3 retries)
   - If GO: Proceed to Engineering
5. **task_blueprint** - Technical blueprint (Engineering Lead)
   - Output: `data/tech_blueprint.md`
6. **task_arch** - Component architecture (Component Architect)
7. **task_audit** - Architecture verification (Architecture Verifier)
8. **task_config** - Configuration files (Stack Configurator)
9. **task_prompts_1** - Cursor prompts 1-3 (Implementation Lead)
10. **task_prompts_2** - Cursor prompts 4-5 (Implementation Lead)

#### Phase 1 Outputs

- `data/design_handoff.md` - Master Design Document
- `data/tech_blueprint.md` - Technical Blueprint
- `cursor_prompts/01_setup.md` - Project setup prompt
- `cursor_prompts/02_atoms.md` - Atomic components prompt
- `cursor_prompts/03_layout.md` - Layout components prompt
- `cursor_prompts/04_features.md` - Feature implementation prompt
- `cursor_prompts/05_polish.md` - Polish and optimization prompt

---

### Phase 2: Code Audit & Quality Assurance

**Purpose**: Audit the generated codebase (from Phase 1) for quality, compliance, accessibility, and market readiness. Generate repair instructions if issues are found.

#### Phase 2 Flow Diagram

```
Generated Codebase (builds/theme_v1/)
    ↓
[QA Lead] → Project Structure Reconnaissance
    ↓
[Code Auditor] → Code Quality Audit
    ↓
[Compliance Officer] → Compliance Check
    ↓
[Technical SEO] → SEO & Performance Audit
    ↓
[Director] → Final Assessment
    ↓
    ├─ NO-GO → Repair Instructions
    └─ GO → Release Notes
```

#### Phase 2 Task Sequence

1. **t1_recon** - Project structure & framework detection (QA Lead)
   - Lists all files
   - Identifies key configuration files
   - Detects framework type
2. **t2_audit** - Code quality audit (Code Auditor)
   - Checks critical source files
   - Verifies TypeScript strictness
   - Checks Tailwind usage
   - Validates "use client" directives
3. **t3_seo** - SEO & performance check (Technical SEO)
   - Reviews metadata structure
   - Checks image optimization
   - Verifies font loading
4. **t4_signoff** - Final verdict (Director)
   - Reviews all audit reports
   - Makes GO/NO-GO decision
   - Generates repair instructions (if NO-GO) or release notes (if GO)

#### Phase 2 Outputs

- `data/audit_result.md` - Final audit report with GO/NO-GO decision
  - If NO-GO: Contains repair instructions
  - If GO: Contains release notes and quality summary

---

## 🎛️ Control Flow & Decision Making

### Executive Control Hierarchy

```
Director of Operations
    │
    ├─ Phase 1 Control
    │   ├─ Reviews Design Handoff
    │   ├─ Checks Design Audit Score (0-100)
    │   ├─ Score < 85 → NO-GO (with feedback)
    │   └─ Score ≥ 85 → GO (proceed to Engineering)
    │
    └─ Phase 2 Control
        ├─ Reviews all audit reports
        ├─ Critical Issues → NO-GO
        ├─ Score > 90 → GO
        └─ Generates repair instructions or release notes
```

### Design Feedback Loop

Phase 1 includes a **feedback loop mechanism** that allows the Director to request revisions:

1. **Initial Design Submission**: Design Lead creates Master Design Document
2. **Director Review**: Director evaluates and scores the design
3. **Decision Point**:
   - **GO**: Proceed to Engineering
   - **NO-GO**: Provide specific feedback
4. **Revision Cycle**: Design Lead refines based on feedback (max 3 retries)
5. **Final Decision**: After max retries, either approve or halt project

### Quality Gates

The system enforces **quality gates** at critical checkpoints:

1. **Design Gate**: Design Audit Score must be ≥ 85
2. **Architecture Gate**: Architecture must pass verification
3. **Code Quality Gate**: Code must pass all audits
4. **Final Gate**: Director's final GO/NO-GO decision

---

## 🛠️ Core Components

### 1. SmartLogger (`core/logger.py`)

**Purpose**: Dual output logging system (terminal + file)

**Features**:
- Preserves ANSI colors in terminal output
- Strips colors in log file for readability
- Timestamped log files in `logs/` directory
- Redirects `stdout` and `stderr`
- Automatic log file rotation

**Usage**:
```python
from core.logger import logger
logger.info("Information message")
logger.warning("Warning message")
logger.error("Error message")
```

### 2. LLM Configuration (`core/llm_config.py`)

**Purpose**: Centralized LLM configuration with department-specific models

**Model Configurations**:
- **Creative** (Design, Marketing): Temperature 0.9
- **Technical** (Engineering, QA): Temperature 0.3
- **Strategic** (Executive, SEO, Research): Temperature 0.7
- **Default**: Temperature 0.7

**Model**: Gemini 2.0 Flash (`gemini/gemini-2.0-flash`)

**Usage**:
```python
from core.llm_config import get_llm

# Department-based selection
llm = get_llm(department="design")  # Uses creative model

# Job type selection
llm = get_llm(job_type="technical")  # Uses technical model
```

### 3. Robust File Tools (`core/robust_tools.py`)

**Purpose**: Project-aware file operations for Phase 2

**Classes**:
- `RobustFileTools.read_file`: Reads file contents with error handling
- `RobustFileTools.list_files`: Lists project files (excludes node_modules, .git, .next)

**Security Features**:
- Path sanitization to prevent directory traversal
- Project root detection
- Automatic path resolution for common directories

**Usage**:
```python
from core.robust_tools import RobustFileTools

# Read a file
content = RobustFileTools.read_file("app/page.tsx")

# List files
files = RobustFileTools.list_files(".")
```

### 4. Basic Tools (`core/tools.py`)

**Purpose**: General utility tools

**Tools**:
- `SearchTool`: Internet search using DuckDuckGo (for market research)

---

## 📊 Data Flow

### Phase 1 Data Flow

```
User Input (Project Description)
    ↓
Market Research (Design Scraper)
    ↓
Strategy & Sitemap (Design Strategist)
    ↓
Master Design Document (Design Lead)
    ↓
    ├─ Director Review
    │   ├─ NO-GO → Feedback → Retry
    │   └─ GO → Continue
    ↓
Technical Blueprint (Engineering Lead)
    ↓
Component Architecture (Component Architect)
    ↓
Architecture Verification (Architecture Verifier)
    ↓
Configuration Files (Stack Configurator)
    ↓
Cursor Prompts (Implementation Lead)
    ↓
Output: cursor_prompts/*.md files
```

### Phase 2 Data Flow

```
Generated Codebase (builds/theme_v1/)
    ↓
Project Reconnaissance (QA Lead)
    ↓
Code Quality Audit (Code Auditor)
    ↓
Compliance Check (Compliance Officer)
    ↓
SEO Audit (Technical SEO)
    ↓
Director Assessment
    ↓
    ├─ NO-GO → Repair Instructions
    └─ GO → Release Notes
    ↓
Output: data/audit_result.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Google API Key for Gemini
- pip package manager

### Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd web-gen-3.0
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**:
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_api_key_here
```

4. **Run the application**:
```bash
python main.py
```

### Usage

#### Main Menu Options

1. **Phase 1**: Start New Project (Research → Design → Engineering)
   - Enter project description/niche
   - System generates Cursor prompts
   - Use prompts in Cursor IDE to build the project

2. **Phase 2**: Audit Existing Code (QA → Security → SEO)
   - Provide path to generated codebase
   - System audits and generates repair instructions (if needed)

3. **Executive**: Interview the Director (Sanity Check)
   - Test the Director agent
   - Verify system is working

4. **System**: Exit

#### Phase 1 Workflow

1. Select option `1` from main menu
2. Enter project description (e.g., "HR Admin Dashboard")
3. System executes:
   - Market research
   - Design strategy
   - Design handoff (with feedback loop if needed)
   - Engineering blueprint
   - Cursor prompt generation
4. Find generated prompts in `cursor_prompts/` directory
5. Use prompts in Cursor IDE to build the project
6. Save generated code to `builds/theme_v1/`

#### Phase 2 Workflow

1. Build your project using Phase 1 prompts
2. Save code to `builds/theme_v1/` (or specify custom path)
3. Select option `2` from main menu
4. Enter project path (or use default)
5. System executes:
   - Project reconnaissance
   - Code quality audit
   - Compliance check
   - SEO audit
   - Director assessment
6. Check `data/audit_result.md` for results
   - If NO-GO: Follow repair instructions
   - If GO: Project is market-ready

---

## 📁 Project Structure

```
web-gen-3.0/
│
├── main.py                          # Main entry point
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
│
├── core/                            # Core utilities
│   ├── llm_config.py               # LLM configuration
│   ├── logger.py                   # Logging system
│   ├── robust_tools.py             # File tools (Phase 2)
│   ├── scraper_tools.py            # Web scraping tools
│   └── tools.py                    # General tools
│
├── departments/                     # AI Agent Departments
│   ├── executive/                   # Executive Department
│   │   └── director.py
│   ├── design/                    # Design Department
│   │   ├── scraper.py
│   │   ├── strategist.py
│   │   ├── wireframer.py
│   │   ├── visualizer.py
│   │   ├── critic.py
│   │   └── lead.py
│   ├── engineering/               # Engineering Department
│   │   ├── lead.py
│   │   ├── architect.py
│   │   ├── verifier.py
│   │   ├── config.py
│   │   ├── implementation.py
│   │   └── docs.py
│   ├── qa/                        # QA Department
│   │   ├── lead.py
│   │   ├── code_auditor.py
│   │   ├── compliance.py
│   │   ├── accessibility.py
│   │   ├── unit.py
│   │   ├── integration.py
│   │   └── tech_seo.py
│   ├── seo/                       # SEO Department
│   │   ├── strategist.py
│   │   └── technical.py
│   ├── marketing/                 # Marketing Department
│   │   └── copywriter.py
│   └── research/                  # Research Department
│       └── collector.py
│
├── phases/                         # Workflow Phases
│   ├── phase_1.py                # Phase 1: Blueprint Generation
│   └── phase_2.py                # Phase 2: Audit & Repair
│
├── data/                          # Data and documentation
│   ├── design_handoff.md         # Design handoff (Phase 1 output)
│   ├── tech_blueprint.md         # Technical blueprint (Phase 1 output)
│   └── audit_result.md           # Audit results (Phase 2 output)
│
├── cursor_prompts/                # Cursor IDE prompts (Phase 1 output)
│   ├── 01_setup.md
│   ├── 02_atoms.md
│   ├── 03_layout.md
│   ├── 04_features.md
│   └── 05_polish.md
│
├── builds/                        # Build outputs
│   └── theme_v1/                 # Generated project (user builds here)
│
└── logs/                          # Application logs
    └── web_gen_*.log              # Timestamped log files
```

---

## 🔐 Security & Safety Features

### Phase 2 Robust Tools

- **Path Sanitization**: Prevents directory traversal attacks
- **Project Root Binding**: Tools are bound to a specific project directory
- **Error Handling**: Graceful failures with descriptive messages
- **File Filtering**: Automatically skips binary files, node_modules, .git, .next

### Framework Detection

- **Reality Check Task**: Prevents "Next.js vs React" hallucination cascade
- **Explicit Framework Detection**: Based on actual file structure
- **Project Structure Analysis**: Identifies framework from configuration files

---

## 🎯 Key Design Patterns

### 1. Sequential Processing

All phases use `Process.sequential` to ensure tasks complete in order. Context passing between tasks ensures information flow.

### 2. Department Hierarchy

Clear separation of concerns:
- **Design** → **Engineering** → **QA**
- Department leads consolidate work before handoff
- Executive oversees entire process

### 3. Project-Aware Tools

Tools are instantiated with project context, preventing path hallucination in Phase 2.

### 4. Dual Output Logging

- Terminal output (colored) for user feedback
- File output (clean) for debugging and records

### 5. Feedback Loops

- Design feedback loop (max 3 retries)
- Director provides specific, actionable feedback
- Iterative improvement until quality threshold is met

---

## 📝 Output Files

### Phase 1 Outputs

- `data/design_handoff.md` - Master Design Document with:
  - Executive Summary
  - Technical Architecture (Sitemap)
  - Component Specifications
  - Design System
  - Design Audit Report (Score 0-100)

- `data/tech_blueprint.md` - Technical Blueprint with:
  - Technical Stack & Standards
  - Feature-Based Folder Structure
  - Data Flow Strategy
  - State Management Rules

- `cursor_prompts/01_setup.md` - Project setup instructions
- `cursor_prompts/02_atoms.md` - Atomic component specifications
- `cursor_prompts/03_layout.md` - Layout component specifications
- `cursor_prompts/04_features.md` - Feature implementation guide
- `cursor_prompts/05_polish.md` - Polish and optimization guide

### Phase 2 Outputs

- `data/audit_result.md` - Final audit report containing:
  - Project Structure Report
  - Code Quality Report
  - Compliance Report
  - SEO & Performance Audit
  - Director's Final Decision (GO/NO-GO)
  - Repair Instructions (if NO-GO) or Release Notes (if GO)

---

## 🔧 Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Required for Gemini LLM access

### Project Paths

- Default build path: `builds/theme_v1/` (configurable in `main.py`)
- Log directory: `logs/` (auto-created)
- Data directory: `data/` (auto-created)

### LLM Configuration

LLM settings can be customized in `core/llm_config.py`:
- Model selection
- Temperature per department
- Department-to-job-type mapping

---

## 🐛 Troubleshooting

### Common Issues

#### Issue: Framework Hallucination
- **Problem**: Agents sometimes assume framework type incorrectly
- **Solution**: Task `t1_recon` explicitly detects framework from file structure

#### Issue: Path Hallucination
- **Problem**: Agents reference non-existent files
- **Solution**: Robust tools bound to project root with path sanitization

#### Issue: Color Codes in Logs
- **Problem**: ANSI codes make logs unreadable
- **Solution**: SmartLogger strips colors from file output

#### Issue: Design Feedback Loop Not Working
- **Problem**: Director feedback not being applied
- **Solution**: Ensure Design Lead receives feedback in task description

#### Issue: XML Files Not Extracted
- **Problem**: Cursor prompts not being saved
- **Solution**: Check regex pattern in `phase_1.py` for XML extraction

---

## 🔮 Future Enhancements

1. **Phase 3**: Automated code generation (integrate builder directly)
2. **Multi-Project Support**: Parallel processing of multiple templates
3. **Custom Agent Tools**: Domain-specific tools for each department
4. **Web UI**: Dashboard for monitoring agent progress
5. **Version Control**: Git integration for codebase tracking
6. **Agent Memory**: Persistent memory across sessions
7. **Advanced Testing**: Automated test generation and execution
8. **Marketplace Integration**: Direct upload to ThemeForest

---

## 📚 Dependencies

- **crewai**: Multi-agent orchestration framework
- **langchain-community**: Tool integrations (DuckDuckGo search)
- **python-dotenv**: Environment variable management
- **pydantic**: Type validation for tools

---

## 📄 License

[Add your license information here]

---

## 🤝 Contributing

[Add contribution guidelines here]

---

## 📞 Support

[Add support information here]

---

**Last Updated**: 2026-01-01  
**Version**: 3.0  
**Powered by**: CrewAI + Google Gemini 2.0 Flash
