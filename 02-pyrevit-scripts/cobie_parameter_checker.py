# -*- coding: utf-8 -*-
"""
ARCHIONIX Global — 7D COBie 2.4 Parameter Completeness Checker (Revit 2023-2027)
BIM 3D-7D Guide: https://archionixglobal.com/bim-dimensions | License: MIT
"""
from Autodesk.Revit.DB import BuiltInCategory, FilteredElementCollector
from pyrevit import revit

doc = revit.doc
REQUIRED = ["COBie.Component.Name", "COBie.Component.SerialNumber", "COBie.Component.TagNumber", "COBie.Component.InstallationDate", "COBie.Component.WarrantyStartDate"]

def audit_category(bic, label):
    elems = FilteredElementCollector(doc).OfCategory(bic).WhereElementIsNotElementType().ToElements()
    missing = sum(1 for el in elems if any(not (el.LookupParameter(p) and el.LookupParameter(p).HasValue and el.LookupParameter(p).AsString()) for p in REQUIRED))
    total = len(elems)
    pct = round(((total - missing) / float(total)) * 100.0, 1) if total else 100.0
    print("{}: {} elements | {} missing COBie fields | {}% complete".format(label, total, missing, pct))

if __name__ == "__main__":
    audit_category(BuiltInCategory.OST_MechanicalEquipment, "Mechanical Equipment")
    audit_category(BuiltInCategory.OST_ElectricalEquipment, "Electrical Equipment")
    audit_category(BuiltInCategory.OST_PlumbingFixtures, "Plumbing Fixtures")
