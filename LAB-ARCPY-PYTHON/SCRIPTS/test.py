import arcpy
arcpy.analysis.Buffer(
r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\INPUT\limites-administratives-agglomeration-nad83.shp", r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\OUTPUT\limites.shp", 
"50 meters")
