import arcpy
import os
#parametres

routes = arcpy.GetParameterAsText(0)
batiment =arcpy.GetParameterAsText(1)
distance =arcpy.GetParameterAsText(2)
out_folder =arcpy.GetParameterAsText(3)

# Autoriser l'ecrasement
arcpy.overwriteOutput=True

#Output
routes_sel = os.path.join(out_folder, "autoroutes.shp")
buffer_out = os.path.join(out_folder, "autoroutes_buffer.shp")
batiments_out = os.path.join(out_folder, "batiments_impactes.shp")

#etape 1
arcpy.AddMessage("Selection des autorautes")
arcpy.Select_analysis(routes, routes_sel, "type ='train'")

# etape 2
arcpy.AddMessage("creation de zone tampon")
arcpy.Buffer_analysis(routes_sel, buffer_out, distance)

# etape 3
arcpy.AddMessage("selection des batiments impactés")
arcpy.MakeFeatureLayer_management(batiments_out, "bat_layer")

arcpy.SelectLayerByLocation_management(
    "bat_layer",
    "INTERSERCT",
    buffer_out
)

arcpy.CopyFeatures_management("bat_layer", batiments_out)

arcpy.AddMessage("traitement terminé")
