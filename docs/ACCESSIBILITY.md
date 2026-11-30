# Accessibility notes

## Implemented

- Semantic page regions, headings, form labels, native inputs, and useful accessible names for actions and controls.
- Visible `:focus-visible` treatment and keyboard-operable native controls/radio cards.
- Palette swatches include labels and pressed state. Weekend status is conveyed by weekday text, not color alone.
- Matrix date cells expose a localized full-date accessible name; invalid trailing cells are hidden from assistive tech.
- Event-format guidance, holiday-pack context, and validation feedback use live regions.
- The preview stage is a focusable `region` with a name and a description of the available gestures, and supports keyboard panning (arrows, `Shift` for a larger step) and zoom (`+`, `-`, `0`).
- Collapsible sections expose `aria-expanded` plus a state-aware accessible label; the zoom toolbar has `role="toolbar"` and labelled controls.
- The Google Calendar dialog uses `role="dialog"` + `aria-modal`, moves focus inside on open, closes on Escape or backdrop click, and restores focus to the button that opened it.
- Status is never conveyed by colour alone: toasts pair colour with an icon and wording, and event errors pair colour with text.
- System-font stacks, responsive controls, adjustable date size, and grid line-weight options.
- Reduced-motion preference suppresses non-essential transitions, animations, and smooth scrolling.

## Important caveats

- Accent-colored text is automatically darkened as needed to meet a 4.5:1 contrast ratio against white, while the chosen accent remains on decorative marks and tints. This calculation does not constitute a complete WCAG audit, and contrast can still vary with paper tone and print media.
- Paper/date cell size is physical, not responsive in the same way as a web form. Ultra-dense arrangements and small paper sizes may be difficult to use.
- Screen-reader and keyboard testing remains a manual release step; see the checklist.
- Browser print dialogs and printer drivers are outside the app's control.

## Reference baseline

WCAG 2.2: https://www.w3.org/TR/WCAG22/
Apple HIG accessibility: https://developer.apple.com/design/human-interface-guidelines/accessibility/
