# Importer arcpy
import arcpy

# Récupérer les paramètres depuis l'outil
input_fc = arcpy.GetParameterAsText(0)
output_fc = arcpy.GetParameterAsText(1)
distance = arcpy.GetParameterAsText(2)

arcpy.AddMessage("Création du buffer...")

arcpy.Buffer_analysis(input_fc, output_fc, distance)

arcpy.AddMessage("Terminé ✔")