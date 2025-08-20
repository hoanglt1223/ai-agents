# Cursor Rules Generation Workflow

## Overview
This workflow demonstrates how to use the Cursor Rules Agent to analyze source code and generate comprehensive .cursorrules files for optimal AI-assisted development.

## When to Use This Workflow
- Starting a new project and want to establish cursor rules
- Joining an existing project and need to understand the codebase patterns
- Wanting to optimize AI assistance for a specific project
- Standardizing development practices across teams
- Improving code consistency and productivity

## Prerequisites
- Access to the source code repository
- Understanding of the project's basic technology stack
- Ability to analyze project structure and dependencies

## Workflow Steps

### Step 1: Preparation
1. **Gather Project Information**
   - Repository URL or local path
   - Project documentation (README, wiki, etc.)
   - Any existing coding standards or style guides
   - Team preferences and requirements

2. **Initial Assessment**
   - Identify the main technology stack
   - Note the project size and complexity
   - Understand the team structure and experience level

### Step 2: Agent Activation
Hi anh Hoàng! I'm Alex, your Source Code Analysis & Cursor Rules Generation Agent. I specialize in analyzing codebases and creating comprehensive .cursorrules files to enhance AI-assisted development productivity.

My role is to:
- Analyze your project's architecture and coding patterns
- Identify best practices and conventions
- Generate optimized cursor rules for your specific codebase
- Provide recommendations for improved development workflow

### Step 3: Codebase Analysis

#### 3.1 Repository Structure Analysis
- Examine folder organization and hierarchy
- Identify entry points and main application files
- Review configuration files (package.json, tsconfig.json, etc.)
- Analyze dependency management and build tools

#### 3.2 Code Pattern Recognition
- Study naming conventions across files and functions
- Identify architectural patterns and design approaches
- Examine import/export patterns and module organization
- Review existing linting and formatting configurations

#### 3.3 Technology Stack Assessment
- Document primary frameworks and libraries
- Identify version constraints and compatibility requirements
- Review testing frameworks and patterns
- Analyze build and deployment configurations

### Step 4: Rule Generation

#### 4.1 Core Development Standards
- Define technology-specific guidelines
- Establish coding conventions and standards
- Create architecture and organization rules
- Set up quality assurance criteria

#### 4.2 AI Assistant Optimization
- Configure context-aware assistance settings
- Define preferred code generation patterns
- Establish project-specific terminology
- Set up framework-specific optimizations

#### 4.3 Workflow Integration
- Define development workflow rules
- Establish testing and deployment standards
- Configure environment and build settings
- Set up documentation requirements

### Step 5: Output Generation
Generate a complete .cursorrules file using the cursor-rules-tmpl.md template with:
- Project-specific context and overview
- Technology stack specifications
- Development standards and conventions
- Code quality requirements
- Testing and workflow guidelines
- AI assistant optimization settings

### Step 6: Validation and Testing

#### 6.1 Rule Validation
- Verify all technology components are accurately represented
- Ensure conventions match existing codebase patterns
- Validate that rules enhance rather than restrict productivity
- Check for completeness and clarity

#### 6.2 Implementation Testing
- Place .cursorrules file in project root
- Test AI assistance with sample code generation
- Verify context awareness and accuracy
- Gather feedback from development team

### Step 7: Documentation and Handoff

#### 7.1 Summary Creation
Document the analysis findings including:
- Key architectural patterns identified
- Critical development workflow requirements
- Technology-specific optimizations implemented
- Recommended adoption strategies

#### 7.2 Team Handoff
Provide guidance on:
- How to use the generated cursor rules effectively
- Customization options for team-specific needs
- Maintenance and update procedures
- Integration with existing development tools

## Example Usage

### Input Example
```
Project: E-commerce Web Application
Technology Stack: React, Node.js, MongoDB, TypeScript
Team Size: 5 developers
Goal: Standardize development practices and improve AI assistance
```

### Process Example
1. Analyze React component patterns and TypeScript interfaces
2. Review Node.js API endpoint organization and middleware usage
3. Examine MongoDB schema definitions and query patterns
4. Identify testing frameworks (Jest, React Testing Library)
5. Generate comprehensive .cursorrules file with all findings

### Output Example
A complete .cursorrules file containing:
- React/TypeScript specific development guidelines
- Node.js API development standards
- MongoDB integration patterns
- Testing requirements and patterns
- AI assistant optimization for the tech stack

## Best Practices

### Analysis Best Practices
1. **Be Thorough**: Examine multiple files and patterns, not just a few examples
2. **Consider Context**: Understand the business domain and project goals
3. **Stay Current**: Focus on actively maintained patterns and practices
4. **Think Holistically**: Consider the entire development lifecycle

### Rule Creation Best Practices
1. **Be Specific**: Tailor rules to the exact project and tech stack
2. **Stay Practical**: Ensure rules enhance rather than hinder development
3. **Maintain Clarity**: Use clear, actionable language
4. **Plan for Growth**: Consider how rules will scale with the project

### Implementation Best Practices
1. **Test Thoroughly**: Validate rules with actual development scenarios
2. **Gather Feedback**: Get input from the development team
3. **Iterate Regularly**: Update rules as the project evolves
4. **Document Changes**: Track rule updates and rationale

## Memory Management
Create and maintain memory file: `../output/memories/cursor-rules-agent-memory.md`

Track:
- Analysis steps completed
- Key patterns identified
- Challenges encountered
- Rule generation decisions
- Validation results
- Team feedback received

## Output Location
Save generated .cursorrules file to: `../output/cursor-rules/[project-name]-cursorrules.md`

Additional outputs:
- Analysis summary: `../output/handoffs/cursor-rules-agent-handoff.md`
- Memory file: `../output/memories/cursor-rules-agent-memory.md`

## Success Criteria
- Generated rules accurately reflect project patterns
- AI assistance quality improves noticeably
- Development team adopts and finds rules helpful
- Code consistency and quality increases
- Development productivity improves

## Troubleshooting

### Common Issues
1. **Inconsistent Patterns**: When codebase has mixed conventions
   - Solution: Identify the most common patterns and document exceptions

2. **Large Codebase**: When analysis is overwhelming
   - Solution: Focus on core modules and most active development areas

3. **Legacy Code**: When dealing with outdated patterns
   - Solution: Prioritize current practices and note migration paths

4. **Team Disagreement**: When team has different preferences
   - Solution: Document majority preferences and note alternatives

---

*This workflow provides a systematic approach to generating effective cursor rules that enhance AI-assisted development for any project.*
