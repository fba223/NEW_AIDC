---
name: Cognitive Utility
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#434655'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#505f76'
  on-secondary: '#ffffff'
  secondary-container: '#d0e1fb'
  on-secondary-container: '#54647a'
  tertiary: '#006242'
  on-tertiary: '#ffffff'
  tertiary-container: '#007d55'
  on-tertiary-container: '#bdffdb'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#d3e4fe'
  secondary-fixed-dim: '#b7c8e1'
  on-secondary-fixed: '#0b1c30'
  on-secondary-fixed-variant: '#38485d'
  tertiary-fixed: '#6ffbbe'
  tertiary-fixed-dim: '#4edea3'
  on-tertiary-fixed: '#002113'
  on-tertiary-fixed-variant: '#005236'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  headline-lg:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  code-block:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  status-msg:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  container-max: 1440px
  sidebar-width: 280px
  utility-panel-width: 400px
  gutter: 24px
  margin-mobile: 16px
  stack-gap: 12px
---

## Brand & Style

The design system is engineered for a high-performance AI agent environment where clarity and task-efficiency are paramount. The brand personality is **Intelligent, Reliable, and Unobtrusive**, positioning the tool as an expert partner rather than a simple chatbot.

The visual style follows a **Modern Corporate** aesthetic with a strong emphasis on functional hierarchy. It utilizes a three-pane architecture—navigation/history, conversation, and utility (plan/artifacts)—to manage cognitive load. The interface uses generous whitespace and a "content-first" approach, where the AI's internal reasoning and final outputs are clearly demarcated through subtle tonal shifts and refined typography.

## Colors

The palette is anchored by **Deep Slate (#0F172A)** for high-legibility text and **Primary Blue (#2563EB)** for critical actions and active states. 

- **Primary:** Used for buttons, active navigation states, and primary focus indicators.
- **Secondary (Slate/Gray):** Used for supporting text, icons, and non-critical UI elements.
- **Surface Tones:** A tiered system of grays (F8FAFC to F1F5F9) distinguishes the "Work Plan" and "Artifact" panels from the main chat thread.
- **Semantic Accents:** High-contrast Emerald (#10B981) for "Completed" or "Success" statuses, Amber (#F59E0B) for "Processing," and Rose (#E11D48) for "Error" states.

## Typography

This design system utilizes **Inter** for all UI and prose elements to ensure maximum readability across varying pixel densities. 

**JetBrains Mono** is reserved strictly for code blocks, tool calls, and technical parameters, providing a clear visual "break" between natural language and machine logic. 

- **Hierarchy:** Use `headline-md` for panel titles (Plan, Artifacts).
- **Instructional Text:** AI reasoning processes should use `body-sm` with a secondary slate color to differentiate from the final response.
- **Status Indicators:** Use `status-msg` in uppercase for labels like "EXECUTING" or "PENDING".

## Layout & Spacing

The layout uses a **Hybrid Fluid-Fixed Grid**. 
- **Desktop:** A three-column structure. The left sidebar (History) and right panel (Plan/Artifacts) are fixed width, while the central chat area is fluid to accommodate wide code blocks or tables.
- **Tablet:** The right panel becomes a collapsable "drawer" to preserve chat legibility.
- **Mobile:** A single-column vertical stack where panels are accessed via a bottom-sheet or tabbed navigation.

**Spacing Rhythm:** A strictly 4px-based system. Component internal padding is typically 12px or 16px, while vertical section spacing in the chat thread is 32px to provide clear separation between distinct AI turns.

## Elevation & Depth

Hierarchy is established through **Tonal Layering** supplemented by **Ambient Shadows**.

1.  **Background (Level 0):** The main application canvas uses a very light neutral gray (#F8FAFC).
2.  **Panels (Level 1):** Sidebars and the artifact area are slightly darker or white with a 1px border (#E2E8F0) to define boundaries without heavy shadows.
3.  **Floating Elements (Level 2):** Input bars, context menus, and tooltips use a soft, diffused shadow (0px 4px 12px rgba(0,0,0,0.05)) to suggest interactivity and focus.
4.  **Active Artifacts:** When a user interacts with a generated code block or plan item, a 2px primary blue border is applied to indicate the active focus.

## Shapes

The design system employs a **Rounded (0.5rem)** shape language to soften the technical nature of the AI interface, making it feel more approachable and modern.

- **Standard Buttons & Inputs:** 0.5rem (8px) corner radius.
- **Cards & Chat Bubbles:** 1rem (16px) corner radius for a distinct "container" feel.
- **Status Tags/Chips:** Full pill-shape (999px) to distinguish them from interactive buttons.

## Components

### Buttons
- **Primary:** Solid blue background, white text. No gradient.
- **Ghost:** Transparent background, slate text, blue border on hover. Used for secondary actions in the Plan panel.

### Input Fields
- The main prompt input should be a large, auto-expanding textarea with a 1px border that glows blue on focus. Include clear iconography for "Attachments" and "Model Selection."

### Artifact Cards
- Used in the right-hand panel. These should feature a header with a file type icon, a "Copy" or "Download" action, and a content area with a subtle light-gray background (#F1F5F9).

### Work Plan Lists
- Interactive checklists. Completed items should strike through and dim to 50% opacity. Current items should have a pulsing "Processing" indicator.

### Reasoning Blocks
- Collapsible sections labeled "Thinking Process." Use a light-gray left-border (4px) to visually "quote" the AI's internal logic.