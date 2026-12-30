# 15-Point Revit Model Health & ISO-19650 QA Checklist (AG-STD-BIM-001)

Maintained by **[ARCHIONIX Global](https://archionixglobal.com)** · [Free AEC & BIM Calculators](https://archionixglobal.com/tools)

| # | QA Gate | Audit Check | Pass Criteria |
|---:|---|---|---|
| 01 | Revit Version Lock | Confirm exact Revit build matches Client BEP | Zero unauthorized version upgrades |
| 02 | Shared Coordinates | Verify Internal Origin, Project Base Point & Survey Point pinned | 0.00 mm drift across links |
| 03 | Levels & Grids | Copy/Monitor grids & levels locked on dedicated workset | No duplicate/unpinned grids |
| 04 | Workset Hygiene | Elements placed on correct discipline/link worksets | Zero elements left on Workset1 |
| 05 | Critical Warnings | Run `revit_warning_auditor.py` & resolve high-severity hits | Zero overlapping rooms/duplicate marks |
| 06 | CAD Import Hygiene | Audit Manage Links -> CAD Formats | Zero exploded DWGs; unused links unloaded |
| 07 | Family Governance | Inspect custom .RFA families & SharedParameters.txt | Parametric, purged, <1.5 MB |
| 08 | Purge & Compact | Purge unused elements & compact central file | Lean file size per discipline |
| 09 | Room Integrity | Audit room bounding, redundant & unplaced rooms | 100% enclosed with valid area/number |
| 10 | Accessible Routes | Check ADA/IBC paths, headroom & NEC working zones | Critical violations resolved or logged |
| 11 | Multi-Trade Clash | Federate Arch + Struct + MEP in Navisworks (gravity-first) | Critical clashes resolved or RFI-logged |
| 12 | Sheet Templates | Verify view templates, browser organization & scale lock | Zero unreferenced views on sheets |
| 13 | Schedules & Tags | Cross-check door, window, equipment & finish schedules | Zero blank marks or placeholders |
| 14 | ISO-19650 Naming | Verify file naming, revision clouds, delta tags & title blocks | 100% compliant with Client CDE/ACC |
| 15 | Export Verification | Validate PDF (300 DPI vector), DWG, NWD & IFC 4 | Visual spot-check on plotted sheets |
