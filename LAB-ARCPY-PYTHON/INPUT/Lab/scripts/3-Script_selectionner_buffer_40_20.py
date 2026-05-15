#Importation de package
import arcpy

# autoriser l'ecrasement
arcpy.env.overwriteOutput=True

#Selectionner fclass=rail
arcpy.analysis.Select(r"C:\Lab\donnees\Merchich\chemins_fer.shp",
                      r"C:\Lab\output\rail",
                      "fclass='rail'")

#Selectionner fclass=tram
arcpy.analysis.Select(r"C:\Lab\donnees\Merchich\chemins_fer.shp",
                      r"C:\Lab\output\tram",
                      "fclass='tram'")

#créer un tompon de train qui egale 40
arcpy.analysis.Buffer(r"C:\Lab\output\rail.shp",r"C:\Lab\output\train_40",40)

#créer un tompon de tram qui esgale 20
arcpy.analysis.Buffer(r"C:\Lab\output\tram.shp",r"C:\Lab\output\tram_20",20)

# afficher un message
print("Le code est parfat")
