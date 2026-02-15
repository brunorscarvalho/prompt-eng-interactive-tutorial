# CLAUDE.md - Codebase Guide for AI Assistants

## Repository Overview

This is **Anthropic's Prompt Engineering Interactive Tutorial** - a comprehensive educational resource designed to teach prompt engineering techniques for Claude AI models. The repository contains two parallel implementations: one for the Anthropic 1P API and one for AWS Bedrock.

### Key Purpose
- **Primary Goal**: Provide hands-on, interactive learning materials for mastering prompt engineering with Claude
- **Target Audience**: Developers, prompt engineers, and AI practitioners at all levels
- **Format**: Jupyter notebooks with integrated exercises, hints, and solutions
- **API Coverage**: Both Anthropic's 1P API and AWS Bedrock implementations

---

## Codebase Structure

```
prompt-eng-interactive-tutorial/
├── README.md                          # Main repository overview and course structure
├── CLAUDE.md                          # This file - guidance for AI assistants
├── .gitignore                         # Git configuration (ignores .DS_Store)
├── Anthropic 1P/                      # Anthropic 1P API implementation
│   ├── 00_Tutorial_How-To.ipynb      # Getting started guide
│   ├── 01_Basic_Prompt_Structure.ipynb
│   ├── 02_Being_Clear_and_Direct.ipynb
│   ├── 03_Assigning_Roles_Role_Prompting.ipynb
│   ├── 04_Separating_Data_and_Instructions.ipynb
│   ├── 05_Formatting_Output_and_Speaking_for_Claude.ipynb
│   ├── 06_Precognition_Thinking_Step_by_Step.ipynb
│   ├── 07_Using_Examples_Few-Shot_Prompting.ipynb
│   ├── 08_Avoiding_Hallucinations.ipynb
│   ├── 09_Complex_Prompts_from_Scratch.ipynb
│   ├── 10.1_Appendix_Chaining Prompts.ipynb
│   ├── 10.2_Appendix_Tool Use.ipynb
│   ├── 10.3_Appendix_Search & Retrieval.ipynb
│   └── hints.py                      # Hint strings and solutions for exercises
├── AmazonBedrock/                     # AWS Bedrock implementation
│   ├── README.md                      # Bedrock-specific documentation
│   ├── CONTRIBUTING.md                # Community contribution guidelines
│   ├── LICENSE                        # Amazon Open Source License
│   ├── requirements.txt                # Python dependencies for Bedrock
│   ├── anthropic/                     # Anthropic 1P API notebooks for Bedrock
│   ├── boto3/                         # AWS Bedrock/boto3 notebooks
│   ├── cloudformation/                # CloudFormation templates
│   │   └── workshop-v1-final-cfn.yml  # Infrastructure as Code for AWS setup
│   └── utils/                         # Utility functions
│       ├── __init__.py                # Python package marker
│       └── hints.py                   # Hints and solutions for Bedrock exercises
```

---

## Directory Descriptions

### `/Anthropic 1P` - Direct Anthropic API Track
- **Purpose**: Jupyter notebooks using the Anthropic 1P API
- **Python Version**: Uses `anthropic` SDK
- **Content Structure**:
  - **Numbered notebooks (00-09)**: Sequential lessons progressing from beginner to advanced
  - **Appendix notebooks (10.x)**: Advanced topics like chaining prompts, tool use, and retrieval
  - **hints.py**: Contains exercise hints and reference solutions as Python strings
- **Progression Path**:
  1. Basic (Chapters 1-3): Fundamentals of prompt structure, clarity, and role assignment
  2. Intermediate (Chapters 4-7): Data separation, formatting, step-by-step reasoning, and few-shot prompting
  3. Advanced (Chapters 8-9): Avoiding hallucinations and building complex production prompts
  4. Appendix: Advanced techniques (prompt chaining, tool use, semantic search)

### `/AmazonBedrock` - AWS Bedrock Track
- **Purpose**: Parallel implementation using AWS Bedrock API
- **Key Files**:
  - **README.md**: Bedrock-specific setup and usage instructions
  - **CONTRIBUTING.md**: Standard open source contribution guidelines
  - **requirements.txt**: Lists `boto3`, `botocore`, `awscli`, and `anthropic` SDK versions
  - **cloudformation/workshop-v1-final-cfn.yml**: Infrastructure template for AWS deployment
  - **anthropic/**: Mirrors the Anthropic 1P notebooks for Bedrock execution
  - **boto3/**: Bedrock-specific implementations using boto3 SDK
  - **utils/hints.py**: Same hints and solutions as Anthropic 1P track
- **AWS Integration**: Uses CloudFormation templates for automated infrastructure setup

---

## Key Development Conventions

### Content Organization
1. **Notebook Naming**: Uses underscores for spaces in filenames (e.g., `02_Being_Clear_and_Direct.ipynb`)
2. **Lesson Structure**: Each notebook contains:
   - Educational content explaining concepts
   - **Example Playground** section at the bottom for experimentation
   - Integrated exercises with grading functions
3. **Exercise Pattern**: Exercises include:
   - Clear instructions and grading criteria
   - Hints stored in `hints.py` (user can request hints)
   - Reference solutions in `hints.py` for comparison
   - Test/grading functions that validate output format and content

### Hint and Solution System (`hints.py`)
- **Format**: Python module with string variables named `exercise_<chapter>_<number>_hint` and `exercise_<chapter>_<number>_solution`
- **Purpose**: Provides progressive hints without immediately spoiling solutions
- **Access Pattern**: Users can view hints to guide their thinking before seeing full solutions
- **Content Type**: Hints are actionable guidance; solutions are complete prompt templates
- **Example Key Names**:
  - `exercise_1_1_hint`: Chapter 1, Exercise 1 hint
  - `exercise_6_1_solution`: Chapter 6, Exercise 1 reference solution

### Code Style
- **Language**: Python for utilities; Jupyter notebooks for content
- **Dependencies**: Minimal - relies on `anthropic` SDK, AWS `boto3`, and standard scientific Python stack
- **XML Tags in Prompts**: Extensively uses XML-style tags (`<categories>`, `<examples>`, `<questions>`, `<answers>`) for semantic structure in prompts
- **Variable Substitution**: Uses curly braces `{VARIABLE}` for template placeholders (e.g., `{TOPIC}`, `{EMAIL}`, `{QUESTION}`)

### Prompt Engineering Patterns
The codebase demonstrates core prompt engineering principles:
1. **Role Assignment**: Giving Claude specific personas (e.g., "You are a master tax accountant")
2. **Structured Output**: Using XML tags and formatting instructions to shape responses
3. **Few-Shot Prompting**: Providing examples within `<examples>` tags
4. **Step-by-Step Reasoning**: Asking Claude to show work and extract relevant information first
5. **Data Separation**: Clearly distinguishing between instructions and data using XML tags
6. **Chain-of-Thought**: Having Claude extract quotes or show reasoning before final answers

---

## Development Workflows

### Adding New Content

#### For Jupyter Notebooks
1. **Create new notebook** following the naming convention: `##_Topic_Name.ipynb`
2. **Structure**:
   - Introduction section explaining the concept
   - Multiple examples with explanations
   - "Example Playground" section for experimentation
   - Exercises with clear grading criteria
3. **Link in README**: Update the table of contents in the appropriate README.md file
4. **Testing**: Manually test all code examples and ensure exercises grade correctly

#### For Exercises and Hints
1. **Add exercise to notebook** with:
   - Clear instructions
   - Grading function that validates output
   - Reference to the hint system
2. **Create hint in `hints.py`**:
   - Name: `exercise_<chapter>_<exercise_number>_hint`
   - Content: Actionable guidance that leads to solution without spoiling it
3. **Create solution in `hints.py`**:
   - Name: `exercise_<chapter>_<exercise_number>_solution`
   - Content: Complete, working prompt template

### Git Workflow

#### Branch Strategy
- Use feature branches for development: `claude/<descriptive-name>`
- Branch naming must match the pattern specified in system instructions
- Always push to the correct branch using `git push -u origin <branch-name>`

#### Commit Message Standards
- Descriptive, concise messages explaining the "why"
- Follow the pattern: `<action> <noun> - <brief description>`
- Examples:
  - "Add new lesson on Chain-of-Thought prompting"
  - "Update hints.py with solutions for Chapter 5 exercises"
  - "Fix CloudFormation template for region compatibility"

#### Common Operations
```bash
# Create and switch to feature branch
git checkout -b claude/<feature-name>

# Stage changes
git add <specific-files>

# Commit with clear message
git commit -m "Descriptive commit message"

# Push to remote
git push -u origin claude/<feature-name>
```

### Testing and Validation

#### Notebook Validation
- Execute all cells to ensure no errors
- Verify exercises grade correctly with sample inputs
- Test hint and solution strings are properly accessible
- Validate all API calls work with appropriate credentials

#### Infrastructure (CloudFormation)
- Use AWS CLI or Console to validate templates: `aws cloudformation validate-template`
- Test infrastructure deployment in a dev AWS account
- Verify all resources launch successfully
- Clean up test resources after validation

---

## Key Dependencies and Versions

### Python Packages (AmazonBedrock)
```
anthropic==0.21.3          # Anthropic 1P API SDK
boto3==1.34.74             # AWS SDK
botocore==1.34.74          # AWS core library
awscli==1.32.74            # AWS CLI
pickleshare==0.7.5         # IPython persistence
```

### Environment Requirements
- Python 3.7+
- Jupyter notebook or JupyterLab environment
- For Anthropic 1P: Valid API key from Anthropic
- For Bedrock: AWS credentials and appropriate IAM permissions
- internet connection for API calls

---

## Important Patterns and Best Practices

### Prompt Engineering Principles Demonstrated
1. **Clarity**: Be explicit about what you want Claude to do
2. **Separation**: Use XML tags to distinguish instructions from data
3. **Examples**: Few-shot prompting with `<examples>` sections
4. **Role Assignment**: Assign relevant personas to improve performance
5. **Step-by-Step**: Break complex tasks into sequential steps
6. **Output Formatting**: Specify exact formatting requirements
7. **Constraint Handling**: Teach Claude to identify and work within constraints

### Content Guidelines
- **Model Reference**: Mentions Claude 3 family (Haiku, Sonnet, Opus)
- **Update Frequency**: Model references may need updating as new models are released
- **Link to Documentation**: Main README links to [Google Sheets version](https://docs.google.com/spreadsheets/d/19jzLgRruG9kjUQNKtCg1ZjdD6l6weA6qRXG5zLIAhC8/edit?usp=sharing) for potentially better UX
- **External Resources**: Links to [official Anthropic documentation](https://docs.anthropic.com/claude/docs/models-overview)

### Documentation Standards
- All content assumes sequential learning from Chapter 1 onwards
- Each notebook is self-contained but builds on previous concepts
- README files provide clear navigation and prerequisites
- Hints guide without spoiling; solutions provide complete reference implementations

---

## Common Tasks for AI Assistants

### When Adding New Exercises
1. **Define learning outcome**: What prompt engineering principle does this teach?
2. **Create grading function**: What specific output indicates success?
3. **Write hint**: Guide users toward the solution without revealing it
4. **Write solution**: Provide a complete, well-commented working example
5. **Test thoroughly**: Verify hint helps and solution works as expected

### When Updating Content
1. **Check cross-references**: Ensure links and chapter references are accurate
2. **Maintain consistency**: Follow established naming, formatting, and structure
3. **Preserve backward compatibility**: Don't break existing exercise references
4. **Update READMEs**: Reflect changes in table of contents or course structure
5. **Version hint.py**: Keep old hints/solutions accessible if removing chapters

### When Creating New Sections
1. **Add to appropriate README**: Update table of contents
2. **Sequence logically**: Place within beginner/intermediate/advanced tiers
3. **Create all notebooks**: Both Anthropic 1P and AmazonBedrock versions if applicable
4. **Add comprehensive hints**: At least one hint per exercise
5. **Provide reference solutions**: Complete working examples

### When Contributing (Based on CONTRIBUTING.md)
1. **Check existing issues**: Avoid duplicate work
2. **Open issue first**: For significant changes, discuss in GitHub issues
3. **Fork and create feature branch**: Isolate your work
4. **Test locally**: Ensure exercises grade and notebooks execute
5. **Write clear commit messages**: Explain the "why" of changes
6. **Address CI failures**: Respond to any automated checks

---

## Repository Context

### Repository Type
- **Public Educational Project**: Open source learning material
- **License**: Amazon Open Source Code of Conduct applies
- **Code of Conduct**: [Amazon OSS Code of Conduct](https://aws.github.io/code-of-conduct)
- **Security**: Report security issues to AWS Security (not public GitHub)

### Related Resources
- **Answer Key**: [Google Sheets version with exercise solutions](https://docs.google.com/spreadsheets/d/1jIxjzUWG-6xBVIa2ay6yDpLyeuOh_hR_ZB75a47KX_E/edit?usp=sharing)
- **Alternative Format**: [Google Sheets interactive version](https://docs.google.com/spreadsheets/d/19jzLgRruG9kjUQNKtCg1ZjdD6l6weA6qRXG5zLIAhC8/edit?usp=sharing) may offer better UX
- **Documentation**: Links to official [Anthropic model documentation](https://docs.anthropic.com/claude/docs/models-overview)

### Maintenance Notes
- Repository is actively maintained by Anthropic and community contributors
- Focus on educational quality and clear explanation of concepts
- Both API implementations should stay synchronized in content
- Regular updates for new Claude models and prompt engineering techniques
- CloudFormation templates require periodic updates for AWS service changes

---

## Quick Reference for Common Edits

| Task | Location | Pattern |
|------|----------|---------|
| Add new lesson | `Anthropic 1P/` and `AmazonBedrock/` | Create `##_Topic_Name.ipynb` |
| Add exercise hint | `Anthropic 1P/hints.py` and `AmazonBedrock/utils/hints.py` | `exercise_<ch>_<num>_hint = """..."""` |
| Add solution | Same hints.py files | `exercise_<ch>_<num>_solution = """..."""` |
| Update navigation | `README.md` or `AmazonBedrock/README.md` | Update Table of Contents section |
| AWS infrastructure | `AmazonBedrock/cloudformation/` | Edit YAML CloudFormation template |
| Dependencies | `AmazonBedrock/requirements.txt` | Add/update package versions |

---

## Summary

This repository is a carefully structured educational resource for prompt engineering. Key principles for contributing:

1. **Sequential Learning**: Content builds logically from basics to advanced
2. **Hands-On Practice**: Exercises with hints and solutions encourage experimentation
3. **Dual Implementation**: Keep Anthropic 1P and Bedrock versions aligned
4. **Clear Structure**: Follow established naming, formatting, and organization patterns
5. **Community First**: Document thoroughly, provide hints, support learning
6. **Quality Content**: Test thoroughly, explain concepts clearly, provide working examples

When working with this repository, prioritize clarity and educational value above all else.
