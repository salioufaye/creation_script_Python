import arcpy

communes = ["sidi", "otmane", "Anfa", "Sbata", "Hay Mahamadi"]
arcpy.env.overwriteOutput = True

for q in communes:
    if q != "Anfa":
        out_path = r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\OUTPUT\{}.shp".format(q)
        arcpy.analysis.Select("Casablanca", out_path, "com_fr='{}'".format(q))
        arcpy.management.AddField(out_path, "quartier", "TEXT", field_length=50)
        
#version equivalante:
# expression = f"com_fr='{q}'"
