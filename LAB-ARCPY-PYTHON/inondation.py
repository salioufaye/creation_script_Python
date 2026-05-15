import arcpy
import os

# Environnement
arcpy.env.overwriteOutput = True

# Paramètres
riviere = arcpy.GetParameterAsText(0)
inondation = arcpy.GetParameterAsText(1)
batiments = arcpy.GetParameterAsText(2)
distance = arcpy.GetParameterAsText(3)
output_folder = arcpy.GetParameterAsText(4)

# Outputs
buffer_out = os.path.join(output_folder, "riviere_buffer.shp")
fusion_out = os.path.join(output_folder, "fusion.shp")
dissolve_out = os.path.join(output_folder, "zones_risque.shp")
out_batiment = os.path.join(output_folder, "batiments_a_risque.shp")

# Étape 1 : Buffer
arcpy.AddMessage(f"Création du buffer ({distance})...")
arcpy.Buffer_analysis(riviere, buffer_out, distance)

# Étape 2 : Union
arcpy.AddMessage("Fusion des zones...")
arcpy.Union_analysis([buffer_out, inondation], fusion_out)

# Étape 3 : Dissolve
arcpy.AddMessage("Nettoyage (dissolve)...")
arcpy.Dissolve_management(fusion_out, dissolve_out)

# Étape 4 : Sélection spatiale
arcpy.AddMessage("Sélection des bâtiments à risque...")

arcpy.MakeFeatureLayer_management(batiments, "bat_layer")

arcpy.SelectLayerByLocation_management(
    "bat_layer",
    "INTERSECT",
    dissolve_out
)
# export
arcpy.CopyFeatures_management("bat_layer", out_batiment)

arcpy.AddMessage("Traitement terminé ✔")