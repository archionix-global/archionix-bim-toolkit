# -*- coding: utf-8 -*-
"""
ARCHIONIX Global — Revit Model Warning Auditor (pyRevit / Revit API 2023-2027)
Exports Revit model warnings + Element IDs to CSV for 15-Point QA reviews.
Free AEC & BIM Tools: https://archionixglobal.com/tools | License: MIT
"""
import csv
from collections import Counter
from datetime import datetime
from pyrevit import forms, revit

doc = revit.doc

def export_warnings_report(out_csv_path):
    warnings = doc.GetWarnings()
    counts = Counter()
    with open(out_csv_path, "w") as f:
        writer = csv.DictWriter(f, fieldnames=["WarningIndex", "Description", "ElementCount", "ElementIDs"])
        writer.writeheader()
        for idx, w in enumerate(warnings, start=1):
            desc = w.GetDescriptionText().replace("\r", " ").replace("\n", " ").strip()
            ids = [str(eid.IntegerValue if hasattr(eid, "IntegerValue") else eid.Value) for eid in w.GetFailingElements()]
            counts[desc] += 1
            writer.writerow({"WarningIndex": idx, "Description": desc, "ElementCount": len(ids), "ElementIDs": "; ".join(ids)})
    print("Total Warnings: {} | Exported to: {}".format(len(warnings), out_csv_path))

if __name__ == "__main__":
    default_name = "{}_Warnings_QA_{}.csv".format(doc.Title.replace(" ", "_"), datetime.now().strftime("%Y%m%d"))
    target = forms.save_file(file_ext="csv", default_name=default_name)
    if target:
        export_warnings_report(target)
