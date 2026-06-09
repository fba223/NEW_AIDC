# EDENSOFT - Design Specification

> EDENSOFT brand template for pre-sales presentations and technical sharing. Style: Professional, tech-oriented, Azure integration.

---

## I. Template Overview

| Property | Description |
|----------|-------------|
| **Template Name** | EDENSOFT (伊登软件品牌模板) |
| **Use Cases** | Pre-sales presentations, technical sharing, Azure solutions |
| **Design Tone** | Professional, tech-forward, trustworthy, corporate |
| **Theme Mode** | Mixed theme (dark blue cover/chapter + light content pages) |

---

## II. Canvas Specification

| Property | Value |
|----------|-------|
| **Format** | Standard 16:9 |
| **Dimensions** | 1280 × 720 px |
| **viewBox** | `0 0 1280 720` |
| **Safe Margins** | 60px (left/right), 50px (top/bottom) |
| **Content Area** | x: 60-1220, y: 140-640 |
| **Title Area** | y: 40-100 |
| **Grid Baseline** | 40px |

---

## III. Color Scheme

### Primary Colors

| Role | Value | Notes |
|------|-------|-------|
| **Primary Dark Blue** | `#0E2841` | Dark backgrounds, headers, important nodes |
| **Accent Blue** | `#156082` | Brand accent, links, highlights |
| **Accent Orange** | `#E97132` | Key emphasis, call-to-action, warm accent |
| **Light Blue** | `#4CA1E7` | Secondary accents, decorative elements |

### Neutral Colors

| Role | Value | Usage |
|------|-------|-------|
| **Background White** | `#FFFFFF` | Main page background |
| **Light Gray BG** | `#E8E8E8` | Secondary backgrounds |
| **Body Text** | `#333333` | Standard text color |
| **Caption Gray** | `#666666` | Subtitles, page numbers |

---

## IV. Typography System

### Font Stack

**Font Stack**: `"等线", "Microsoft YaHei", "PingFang SC", sans-serif`

### Font Size Hierarchy

| Level | Usage | Size | Weight |
|-------|-------|------|--------|
| H1 | Cover main title | 56-64px | Bold |
| H2 | Page title | 36-40px | Bold |
| H3 | Section/card title | 24-28px | Bold |
| P | Body content | 18-22px | Regular |
| Caption | Supplementary text | 14-16px | Regular |

---

## V. Page Structure

### General Layout

| Area | Position/Height | Description |
|------|-----------------|-------------|
| **Top** | y=0-100 | Title area, logo, decorative lines |
| **Content** | y=140-640 | Main content area |
| **Footer** | y=680-720 | Page number and section info |

### Decorative Design

- **Top accent bar**: Blue color block as brand identifier
- **Geometric shapes**: Clean geometric accents for tech feel
- **Subtle gradients**: Dark-to-blue gradients for section pages

---

## VI. Page Types

### 1. Cover Page (01_cover.svg)

- **Layout**: Left-right asymmetric or centered
- **Background**: Deep blue gradient (#0E2841 → #156082)
- **Company logo area**: Top-left or bottom
- **Title**: Large white text, left-aligned
- **Subtitle**: Smaller accent-colored text
- **Azure integration hint**: Optional Azure logo placement

### 2. Chapter Page (02_chapter.svg)

- **Background**: Full dark blue gradient
- **Center**: Large chapter number + title
- **Decoration**: Minimalist geometric accents

### 3. Table of Contents (02_toc.svg)

- **Layout**: Left sidebar with chapter list
- **Left Side**: Dark sidebar with "目录" or "CONTENTS"
- **Right Side**: Numbered chapter entries

### 4. Content Page (03_content.svg)

- **Top**: Minimalist title bar with blue accent
- **Background**: Pure white
- **Content**: Flexible layout for various content types
- **Footer**: Page number, section name

### 5. Ending Page (04_ending.svg)

- **Background**: Dark blue gradient (echoing cover)
- **Center**: "THANKS" or "谢谢"
- **Contact info**: Company address and details
- **Decoration**: Wave curves or geometric elements

---

## VII. Layout Modes (Recommended)

| Layout | Use Case |
|--------|----------|
| Full-image background + text overlay | Cover, emotional pages |
| Left-right split | Feature comparisons |
| Three-column cards | Feature lists, team |
| Top-bottom split | Timelines, processes |
| Center-radiating | Core concepts |
| Waterfall / Z-pattern | Storytelling, case studies |

---

## VIII. Spacing Specification

- **Card padding**: 20-30px
- **Section gap**: 40px
- **Element gap**: 20px
- **Icon size**: 32-48px
- **Corner radius**: 8-12px for cards

---

## IX. SVG Technical Constraints

### Mandatory Rules

1. viewBox: `0 0 1280 720`
2. Use `<rect>` for backgrounds
3. Use `<tspan>` for text wrapping
4. Use `fill-opacity` / `stroke-opacity` for transparency
5. Prohibited: `clipPath`, `mask`, `<style>`, `class`, `foreignObject`
6. Prohibited: `textPath`, `animate*`, `script`, `<symbol>`+`<use>`
7. Define gradients in `<defs>`

---

## X. Placeholder Specification

| Placeholder | Purpose | Applicable Template |
|------------|---------|-------------------|
| `{{TITLE}}` | Main title | Cover |
| `{{SUBTITLE}}` | Subtitle | Cover |
| `{{DATE}}` | Date | Cover |
| `{{AUTHOR}}` | Author / Organization | Cover |
| `{{CHAPTER_NUM}}` | Chapter number | Chapter page |
| `{{CHAPTER_TITLE}}` | Chapter title | Chapter page |
| `{{PAGE_TITLE}}` | Page title | Content page |
| `{{CONTENT_AREA}}` | Content area | Content page |
| `{{PAGE_NUM}}` | Page number | Content page, ending |
| `{{THANK_YOU}}` | Thank-you message | Ending page |
| `{{CONTACT_INFO}}` | Contact info | Ending page |
| `{{TOC_ITEM_1_TITLE}}` | TOC item 1 | TOC page |
| `{{TOC_ITEM_2_TITLE}}` | TOC item 2 | TOC page |
| `{{TOC_ITEM_3_TITLE}}` | TOC item 3 | TOC page |
| `{{TOC_ITEM_4_TITLE}}` | TOC item 4 | TOC page |
| `{{TOC_ITEM_5_TITLE}}` | TOC item 5 | TOC page |

---

## XI. Brand Elements

### Company Name

- Chinese: 深圳市伊登软件有限公司
- English: EDEN INFORMATION SERVICE LIMITED
- Short: EDENSOFT

### Brand Colors (from source PPT)

- Primary: #0E2841 (deep blue)
- Accent: #156082 (blue)
- Warm accent: #E97132 (orange)
- Background: #FFFFFF / #E8E8E8

---

## XII. Usage Notes

1. This is a professional pre-sales template for Azure/AI solutions
2. The orange accent (#E97132) should be used sparingly for key highlights
3. Content pages maintain maximum flexibility for various content types
4. Azure branding elements can be incorporated as needed
