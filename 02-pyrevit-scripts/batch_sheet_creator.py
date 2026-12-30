# -*- coding: utf-8 -*-
"""
ARCHIONIX Global — Batch Revit Sheet Creator (pyRevit / Revit API 2023-2027)
Creates Revit sheets from CSV (SheetNumber,SheetName), skipping duplicates safely.
Free AEC & BIM Tools: https://archionixglobal.com/tools | License: MIT
"""
import csv, os
from Autodesk.Revit.DB import BuiltInCategory, FilteredElementCollector, Transaction, ViewSheet
from pyrevit import forms, revit

doc = revit.doc

def run_batch_sheet_creator(csv_path):
    if not csv_path or not os.path.exists(csv_path):
        return
    tblocks = FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_TitleBlocks).WhereElementIsElementType().ToElements()
    if not tblocks:
        raise RuntimeError("No Title Block families found.")
    tb = tblocks[0]
    existing = {s.SheetNumber.strip().upper() for s in FilteredElementCollector(doc).OfClass(ViewSheet).ToElements()}
    created, skipped = 0, 0
    t = Transaction(doc, "ARCHIONIX Batch Create Sheets")
    t.Start()
    try:
        with open(csv_path, "r") as f:
            for row in csv.DictReader(f):
                num, name = (row.get("SheetNumber") or "").strip(), (row.get("SheetName") or "").strip()
                if not num or num.upper() in existing:
                    skipped += 1
                    continue
                sh = ViewSheet.Create(doc, tb.Id)
                sh.SheetNumber = num
                if name:
                    sh.Name = name
                existing.add(num.upper())
                created += 1
        t.Commit()
    except Exception:
        t.RollBack()
        raise
    print("Created: {} | Skipped: {}".format(created, skipped))

if __name__ == "__main__":
    run_batch_sheet_creator(forms.pick_file(file_ext="csv", title="Select Sheet List CSV"))
