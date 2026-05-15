import arcpy

arcpy.env.overwriteOutput=True

communes=["Sidi Othmane","Anfa","Sbata","Hay Mohammadi"]

for i in communes:
    if (i!="Anfa"):
        arcpy.analysis.Select(r"C:\Lab\donnees\Merchich\Casablanca.shp",r"C:\Lab\output\{}".format(i),"com_fr='{}'".format(i))
        arcpy.management.AddField(r"C:\Lab\output\{}.shp".format(i),"Quartiers","TEXT",100)
