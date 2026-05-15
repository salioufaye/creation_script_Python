import arcpy

arcpy.mapping.MapDocument("CURRENT")
mxd =arcpy.mapping.MapDocument("CURRENT")
mxd.author ="mame Gora Faye"
mxd.author
arcpy.management.AddField("Casablanca","nv_champ", "TEXT")
arcpy.management.AddField("Casablanca","nv_champ1", "FLOAT")
arcpy.management.CalculateField("Casablanca","nv_champ","!region_fr! + !com_fr!", "PYTHON")

