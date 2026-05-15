# importation du package

import arcpy

# Accpeter l'ecrasement

arcpy.env.overwriteOutput=True

# Un espace de travil
arcpy.env.workspace='C:\Lab\donnees\Merchich'
# la fonction souhaitée
arcpy.analysis.Buffer('chemins_fer.shp',
                      'cheimn_20.shp',20)

# un message d'information

print("c'est fait!")
