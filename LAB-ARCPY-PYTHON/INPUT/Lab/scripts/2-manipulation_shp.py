# importer package

import arcpy

# Autoriser l'ecrasement

arcpy.env.overwriteOutput=True

# Definir une variable qui permet de contenir le chemin de mon fichier mxd

chemin=r"C:\Lab\Ville_Casablanca.mxd"
 
# Instancier l'objet de document cartographique (MapDocument)

mxd=arcpy.mapping.MapDocument(chemin)

# Ajouter une colonne de type TEXT

arcpy.management.AddField(arcpy.mapping.ListLayers(mxd)[1],"PC","TEXT")

# Ajouter une colonne de type float

arcpy.management.AddField(arcpy.mapping.ListLayers(mxd)[1],"pop_somme","float")

# Faire la concaténation de deux colonnes de type text (prov_fr, com_fr)

arcpy.management.CalculateField(arcpy.mapping.ListLayers(mxd)[1],"PC","!prov_fr!"+"!com_fr!","PYTHON")

# Calculer la somme de deux colonnes de type float (pop_m,pop_f)

arcpy.management.CalculateField(arcpy.mapping.ListLayers(mxd)[1],"pop_somme","!pop_f!+!pop_m!","PYTHON")

# Sauvgarder le fichier MXD
mxd.save()

print "c'est bon!!!!!"
