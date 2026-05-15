arcpy.analysis.Select("chemins_fer",r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\INPUT\Lab\output\rail","fclass='rail'")
arcpy.analysis.Select("chemins_fer",r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\INPUT\Lab\output\type_rail","fclass='rail'")
 arcpy.analysis.Select("chemins_fer",r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\INPUT\Lab\output\type_tram","fclass='tram'")
arcpy.analysis.Select("chemins_fer",r"C:\Users\mameg\OneDrive\Documents\LAB-ARCPY-PYTHON\INPUT\Lab\output\type_tram","fclass='tram'")
arcpy.Buffer_analysis("type_rail","C:\\Users\\mameg\\OneDrive\\Documents\\LAB-ARCPY-PYTHON\\INPUT\\Lab\\output\train_buffer","20 meters")
arcpy.Buffer_analysis("type_rail",r"C:\\Users\\mameg\\OneDrive\\Documents\\LAB-ARCPY-PYTHON\\INPUT\\Lab\\output\train_buffer","20 meters")
arcpy.Buffer_analysis("type_tram",r"C:\\Users\\mameg\\OneDrive\\Documents\\LAB-ARCPY-PYTHON\\INPUT\\Lab\\output\tram_buffer","30 meters")

