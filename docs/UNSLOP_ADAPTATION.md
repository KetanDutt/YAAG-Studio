# Unslop adaptation and attribution

This project's design review methodology is adapted from **Unslop**, created by Damir Sokolovsky (@heydamir): https://github.com/heydamir/unslop

Unslop is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribution: Damir Sokolovsky, “Unslop,” https://github.com/heydamir/unslop, CC BY 4.0. This file records the attribution for this adaptation.

The source's useful process—inspect the real product, name specific visual problems, derive a direction from the product, refine in deliberate passes, and check the result—was applied to YAAG Studio. The source skill itself and its screenshots/examples are not copied into this project. The implementation choices here are original to YAAG Studio and its user-provided wall-calendar reference.

## Adapted principles

- Keep existing calendar functionality and content; refine the actual product instead of replacing it with a mockup.
- Let the generated calendar be the meaningful visual moment; keep navigation and controls quiet.
- Use an editorial print-studio world (paper, ink, fine rules, one steel blue) rather than generic SaaS decoration.
- Apply translucent blur only to the functional top toolbar, with a high-opacity fallback. Keep the paper/date content opaque and printable.
- Use a product-specific calendar-grid mark rather than a generic decorative symbol.
- Apply responsive, typography, control, motion, and accessibility refinements without adding a framework or runtime dependency.

## Apple Liquid Glass inspiration

The implementation borrows only the broader idea of a distinct, translucent functional layer. It does not copy Apple's proprietary assets or exact interface. Apple's current materials guidance recommends keeping Liquid Glass in functional/navigation layers and using it sparingly; the calendar page remains a standard opaque content surface.

Apple Human Interface Guidelines, Materials: https://developer.apple.com/design/human-interface-guidelines/materials
Apple Human Interface Guidelines, Motion: https://developer.apple.com/design/human-interface-guidelines/motion

## 1.2.0 pass — how each Unslop-style question was answered

The source's stance is that a product should look like *itself*, not like a template. Rather than restyle everything, each screen element had to justify its decoration:

| Question | Answer for YAAG Studio |
|---|---|
| What is the one thing worth looking at? | The year sheet — its rules, date grid, and handwritten space. Nothing else competes. |
| What can be removed? | Competing gradient washes, a second accent hue, ad-hoc font sizes, redundant nested borders, and labels that repeated their own control. |
| What makes it unmistakably this product? | A 12-cell calendar mark, millimetre-accurate paper on a cool grey desk surface, and the live "A2 · Landscape" readout that says you are looking at a real sheet. |
| Where does glass belong? | Only where it signals "this floats above your document": topbar, settings panel, preview toolbar, dialog, toast. Never on the sheet, never on form fields, never on text. |
| What should motion do? | Confirm a state change in under a third of a second. Collapse, rise, fade, settle. No idle animation anywhere. |
| What should the interface never do? | Make the user wait to see their own calendar, hide a control's meaning behind an icon at small widths, or suggest the printed page looks different from the preview. |

### Deliberate restraint decisions

- One filled (primary) control on screen at a time. Secondary actions stay translucent; the destructive **Reset to defaults** action sits in the panel footer, separated from the build flow.
- Three glass strengths, not a free-for-all. Adding a fourth material was rejected because it would blur the layering hierarchy.
- The palette swatches keep all nine original colours including Cobalt. They describe the *printed artifact*, so trimming them to match the interface theme would remove user capability for purely stylistic reasons.
- Richness is concentrated twice: the printed sheet itself and the annual date matrix (the signature content view). Every other surface stays quiet.
- Dark mode is a re-lit room, not an inversion: deep slate-blue canvas, ice-blue accent, and unchanged print output.
