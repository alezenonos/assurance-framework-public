# Standards crosswalks

**In short:** one file per external standard, listing its items and the framework controls that produce evidence for each. `scripts/export_catalogue.py` adds each control's items to its `mappings` in `catalogue/controls.json` and writes the crosswalks to `catalogue/standards.json` ([schema](../../schemas/standards.schema.json)), so tools can report coverage by standard.

> [!NOTE]
> The mappings are ours and are not endorsed by the standards' authors. A mapped control produces evidence relevant to an item; it does not mean the item is met, and no file here is a compliance or conformance claim. An item with no controls is a known gap, listed on purpose.

Fields of each file:

| Field | Meaning |
|---|---|
| `id` | Stable key, also the taxonomy name in each control's `mappings` |
| `title`, `edition`, `status`, `url`, `licence`, `grade` | The source as pinned: `status` is `final` or `draft`; `grade` as in the [standards watchlist](../../standards/watchlist.yaml) |
| `granularity` | What one item is: a chapter, practice, requirement, risk or characteristic |
| `groups` | Optional headings that items belong to, such as SAMM's business functions or the CRA's Annex I parts |
| `items` | Each item's `id`, a short `title`, optional `group`, the `controls` mapped to it and an optional `note` |

Mappings stated in the control documents themselves, such as the agent controls' OWASP risk tags, are merged in, so a crosswalk lists every item even where its controls come from elsewhere. The export fails when a file does not match the schema's `standard` definition (quote numeric IDs and editions: YAML reads `1.10` as a number), names an unknown control, repeats an item, group or control, or when a control document tags an item its crosswalk does not list.

Item titles are short names for finding the item in the source. Read the source for the requirement itself. Change a mapping through the [control lifecycle](../../methodology/control-lifecycle.md): a mapping change is a catalogue change and goes in the changelog.
