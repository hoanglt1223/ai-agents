# Novel Continuation AI Agents - Master Instructions

## Tổng Quan Hệ Thống
Hệ thống Novel-Agents được thiết kế để phân tích và viết tiếp truyện chữ dài (900+ chương) với độ nhất quán cao về thế giới, nhân vật và cốt truyện.

## Agents Chuyên Biệt

### 1. Source-Material Agent: `../agents/source-material-agent.md` (Cho Truyện Đồng Nhân)
- **Mục đích**: Phân tích nguyên tác gốc (Dragon Ball, etc.) để tạo foundation cho fanfiction
- **Input**: Source material (anime/manga/novel)
- **Output**: Complete source analysis với power systems, characters, world rules

### 2. Story-Analyzer Agent: `../agents/story-analyzer-agent.md`
- **Mục đích**: Phân tích toàn bộ nội dung đã có, tóm tắt cốt truyện chính, arc nhân vật
- **Input**: File text/documents chứa 900 chương (+ source analysis cho fanfiction)
- **Output**: Story analysis document với timeline, key events, character arcs

### 2. Character-Profile Agent: `../agents/character-profile-agent.md` 
- **Mục đích**: Xây dựng hồ sơ chi tiết các nhân vật, tính cách, mối quan hệ, power levels
- **Input**: Story analysis + character mentions 
- **Output**: Detailed character profiles, relationship maps

### 3. World-Building Agent: `../agents/world-building-agent.md`
- **Mục đích**: Phân tích và duy trì tính nhất quán của thế giới truyện (magic system, geography, politics)
- **Input**: Story analysis + world-building references
- **Output**: World bible, rules, systems documentation

### 4. Plot-Continuity Agent: `../agents/plot-continuity-agent.md`
- **Mục đích**: Đảm bảo cốt truyện liên tục, theo dõi foreshadowing, plot threads, mysteries
- **Input**: All previous analysis + current plot status
- **Output**: Plot threads tracker, continuity rules

### 5. Chapter-Writer Agent: `../agents/chapter-writer-agent.md`
- **Mục đích**: Viết nội dung chương mới dựa trên tất cả phân tích từ các agent khác
- **Input**: All agent outputs + specific chapter requirements
- **Output**: New chapter content matching original style

## Templates Tương Ứng
- Source Material Template: `../templates/source-material-template.md` (Cho Fanfiction)
- Fanfiction World Template: `../templates/fanfiction-world-template.md` (Cho Đồng Nhân)
- Story Analysis Template: `../templates/story-analysis-template.md`
- Character Profile Template: `../templates/character-profile-template.md`
- World Building Template: `../templates/world-building-template.md`
- Plot Continuity Template: `../templates/plot-continuity-template.md`
- Chapter Writing Template: `../templates/chapter-writing-template.md`

## Quy Trình Làm Việc

### Phase 1: Analysis (Phân Tích)
1. **Story-Analyzer Agent** - Đọc và phân tích toàn bộ 900 chương
2. **Character-Profile Agent** - Xây dựng profiles từ story analysis
3. **World-Building Agent** - Tạo world bible từ story analysis
4. **Plot-Continuity Agent** - Map tất cả plot threads và mysteries

### Phase 2: Preparation (Chuẩn Bị)
- Tổng hợp tất cả analysis
- Xác định điểm bắt đầu cho chương mới
- Định hướng cốt truyện tiếp theo

### Phase 3: Writing (Viết)
- **Chapter-Writer Agent** sử dụng tất cả analysis để viết chương mới
- Review và refine để đảm bảo consistency

## Nguyên Tắc Quan Trọng

### 1. Consistency First (Nhất Quán Trước Tiên)
- Không bao giờ contradict thông tin đã có
- Duy trì character voice và personality
- Tuân thủ world rules đã thiết lập

### 2. Style Matching (Bám Sát Phong Cách)
- Phân tích và copy writing style của tác giả gốc
- Duy trì tone, pacing, dialogue patterns
- Sử dụng vocabulary và phrases tương tự

### 3. Plot Progression (Tiến Triển Cốt Truyện)
- Không rush major plot points
- Duy trì mystery và tension
- Respect established character development arcs

## Hướng Dẫn Thực Thi

### Trước Khi Chạy Agent:
1. Chào "Hi anh Hoàng" và giới thiệu agent name + role
2. Tạo memory file `../output/memories/{agent-name}-memory.md`
3. Cập nhật memory sau mỗi bước

### Khi Hoàn Thành:
1. Lưu output vào `../output/`
2. Tạo handoff summary vào `../output/handoffs/{agent-name}-handoff.md`
3. Recommend next steps cho agent tiếp theo

### Định Dạng Output:
- Documents: Markdown format
- Analysis data: Structured tables/lists
- Character relationships: Diagrams (Mermaid/SVG)

## Workflow Chính
- **Complete Analysis**: `../workflows/complete-analysis-workflow.md` (Cho Original Fiction)
- **Fanfiction Analysis**: `../workflows/fanfiction-analysis-workflow.md` (Cho Truyện Đồng Nhân)
- **Chapter Writing**: `../workflows/chapter-writing-workflow.md`

## Hỗ Trợ Đặc Biệt

### Truyện Đồng Nhân (同人小说)
- Source Material Agent cho phân tích nguyên tác
- Fanfiction-specific templates
- Cultural fusion guidelines (Tiên Hiệp/Huyền Huyễn integration)
- Canon respect với creative freedom balance

### Thể Loại Supported
- **Tiên Hiệp (仙侠)**: Cultivation systems, Daoist philosophy, sect structures
- **Huyền Huyễn (玄幻)**: Bloodline powers, magic academies, dimensional travel
- **Đồng Nhân**: Dragon Ball, Naruto, One Piece, etc. fanfiction
- **Original Fiction**: Bất kỳ thể loại nào
