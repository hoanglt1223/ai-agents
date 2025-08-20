# Complete Novel Analysis Workflow

## Workflow Overview
Workflow này sẽ thực hiện phân tích toàn diện 900+ chương của truyện để chuẩn bị cho việc viết tiếp. Bao gồm 4 phases với 5 agents chuyên biệt.

## Prerequisites
- Tất cả 900+ chương của truyện đã có sẵn
- Files đã được organize và accessible
- Đủ thời gian để phân tích chi tiết (có thể mất 1-2 ngày)

---

## Phase 1: Story Foundation Analysis

### Agent 1: Story-Analyzer Agent (Minh Trí)
**Estimated Time:** 4-6 hours
**Input:** Toàn bộ 900+ chương
**Output:** Comprehensive story analysis

#### Execution Steps:
1. **Preparation**
   ```
   Hi anh Hoàng! Tôi là Minh Trí - Story Analyzer Agent. 
   Tôi sẽ phân tích toàn bộ 900+ chương để tạo foundation cho việc viết tiếp truyện.
   ```

2. **Create memory file:**
   - `novel-agents/output/memories/story-analyzer-memory.md`

3. **Analysis Process:**
   - Read all chapters systematically
   - Create chapter-by-chapter breakdown
   - Identify main plot threads và character arcs
   - Analyze writing style patterns
   - Document world-building elements
   - Create comprehensive timeline

4. **Output Creation:**
   - Use template: `novel-agents/templates/story-analysis-template.md`
   - Save to: `novel-agents/output/story-analysis-report.md`

5. **Handoff Creation:**
   - Create: `novel-agents/output/handoffs/story-analyzer-handoff.md`
   - Include: Key characters, world overview, plot status, style guidelines

#### Success Criteria:
- [ ] All major characters identified
- [ ] Timeline is chronologically accurate
- [ ] Writing style patterns documented
- [ ] World rules clearly defined
- [ ] Current story status clear

---

## Phase 2: Detailed Component Analysis

### Agent 2: Character-Profile Agent (Quỳnh Mai)
**Estimated Time:** 3-4 hours
**Input:** Story analysis + handoff from Agent 1
**Depends on:** Story-Analyzer completion

#### Execution Steps:
1. **Introduction & Preparation**
   ```
   Hi anh Hoàng! Tôi là Quỳnh Mai - Character Profile Agent.
   Dựa trên analysis của Minh Trí, tôi sẽ tạo detailed character profiles.
   ```

2. **Memory Management:**
   - Create: `novel-agents/output/memories/character-profile-memory.md`
   - Read: `novel-agents/output/handoffs/story-analyzer-handoff.md`

3. **Character Analysis:**
   - Process character list from story analysis
   - Create detailed profiles cho main characters
   - Map relationship dynamics
   - Document character voices và speech patterns
   - Track character development arcs

4. **Output Creation:**
   - Use template: `novel-agents/templates/character-profile-template.md`
   - Create individual profiles: `novel-agents/output/characters/[character-name]-profile.md`
   - Create overview: `novel-agents/output/character-profiles-summary.md`

5. **Handoff Preparation:**
   - Create: `novel-agents/output/handoffs/character-profile-handoff.md`

### Agent 3: World-Building Agent (Thế Minh)
**Estimated Time:** 2-3 hours
**Input:** Story analysis + character profiles
**Runs in parallel with:** Character-Profile Agent

#### Execution Steps:
1. **Introduction & Setup**
   ```
   Hi anh Hoàng! Tôi là Thế Minh - World Building Agent.
   Tôi sẽ tạo comprehensive world bible từ story analysis.
   ```

2. **Memory Management:**
   - Create: `novel-agents/output/memories/world-building-memory.md`
   - Read story analysis và character context

3. **World Documentation:**
   - Extract world systems from story analysis
   - Document magic/power systems
   - Map geography và important locations
   - Detail social/political structures
   - Create cultural context

4. **Output Creation:**
   - Use template: `novel-agents/templates/world-building-template.md`
   - Save to: `novel-agents/output/world-bible.md`

5. **Handoff Creation:**
   - Create: `novel-agents/output/handoffs/world-building-handoff.md`

---

## Phase 3: Plot Continuity Analysis

### Agent 4: Plot-Continuity Agent (Đăng Khoa)
**Estimated Time:** 2-3 hours
**Input:** All previous analysis outputs
**Depends on:** Character-Profile và World-Building completion

#### Execution Steps:
1. **Introduction & Coordination**
   ```
   Hi anh Hoàng! Tôi là Đăng Khoa - Plot Continuity Agent.
   Tôi sẽ tổng hợp tất cả analysis để ensure perfect continuity cho future chapters.
   ```

2. **Memory & Input Processing:**
   - Create: `novel-agents/output/memories/plot-continuity-memory.md`
   - Read all previous handoffs
   - Integrate character, world, và story analysis

3. **Continuity Analysis:**
   - Track all active plot threads
   - Verify timeline consistency
   - Map character arc progressions
   - Identify foreshadowing elements
   - Document continuity rules

4. **Output Creation:**
   - Use template: `novel-agents/templates/plot-continuity-template.md`
   - Save to: `novel-agents/output/plot-continuity-report.md`

5. **Final Handoff:**
   - Create: `novel-agents/output/handoffs/plot-continuity-handoff.md`
   - Prepare comprehensive briefing cho Chapter-Writer

---

## Phase 4: Integration & Preparation

### Integration Review
**Time:** 1 hour
**Purpose:** Ensure all components work together

#### Integration Steps:
1. **Cross-Reference Verification**
   - Verify character profiles match story analysis
   - Ensure world bible aligns với character backgrounds
   - Confirm plot continuity encompasses all elements

2. **Gap Identification**
   - Identify missing information
   - Flag potential inconsistencies
   - Note areas needing clarification

3. **Synthesis Creation**
   - Create master reference guide
   - Compile quick-reference sheets
   - Prepare writer's guidelines

### Final Preparation for Writing
**Time:** 30 minutes

#### Preparation Tasks:
1. **Writer's Package Creation**
   - Compile all analysis outputs
   - Create quick-reference guides
   - Prepare chapter-writing checklist

2. **Handoff to Chapter-Writer**
   - All analysis complete
   - Continuity verified
   - Guidelines established
   - Ready for chapter creation

---

## Workflow Quality Assurance

### Completion Checklist
- [ ] Story-Analyzer: Complete analysis với timeline
- [ ] Character-Profile: All main characters profiled
- [ ] World-Building: Comprehensive world bible created
- [ ] Plot-Continuity: All threads tracked và verified
- [ ] Integration: All components cross-referenced
- [ ] Handoffs: Complete briefing for Chapter-Writer

### Quality Verification
- [ ] No contradictions between agent outputs
- [ ] All major story elements covered
- [ ] Continuity rules clearly defined
- [ ] Writing guidelines established
- [ ] Character voices documented
- [ ] World consistency maintained

### Success Metrics
- **Completeness:** All story elements analyzed
- **Consistency:** No contradictions in analysis
- **Usability:** Clear guidelines for writers
- **Accuracy:** Faithful to original material

---

## Post-Workflow Actions

### Documentation Organization
1. **Create master index** of all outputs
2. **Organize reference materials** by type
3. **Prepare quick-access guides** for writing
4. **Archive analysis data** for future reference

### Next Steps
1. **Review all outputs** for completeness
2. **Test analysis quality** với sample writing
3. **Refine guidelines** based on initial tests
4. **Proceed to chapter writing** workflow

### Maintenance Plan
- Regular updates as new chapters written
- Continuity verification after each chapter
- Character profile updates for development
- World bible expansion as needed

---

## Workflow Execution Command

Để chạy complete analysis workflow:

```bash
# Phase 1
Execute novel-agents/agents/story-analyzer-agent.md
Wait for completion → story-analysis-report.md

# Phase 2 (Parallel)
Execute novel-agents/agents/character-profile-agent.md
Execute novel-agents/agents/world-building-agent.md
Wait for both completions

# Phase 3
Execute novel-agents/agents/plot-continuity-agent.md
Wait for completion → plot-continuity-report.md

# Phase 4
Integration review và final preparation
```

## Emergency Procedures

### If Agent Fails:
1. Check input data quality
2. Review agent memory files
3. Restart from last successful checkpoint
4. Escalate to manual review if needed

### If Integration Issues:
1. Identify conflicting information
2. Return to source agent for clarification
3. Update analysis as needed
4. Re-verify integration

### If Quality Issues:
1. Review against original material
2. Identify specific problems
3. Re-run relevant agent
4. Update quality standards

