# Compilador CassieScript → Python
import tempfile
import os
import subprocess
import re


class CassieApps:

    def __init__(self):
        self.script = ""

    def agregarScript(self, script):
        self.script = script
        print("CassieScript recibido:\n", self.script)

    def ejecutar(self):

        codigo_py = self.script

         # Reemplazo slice estilo cs → Python
        codigo_py = re.sub(r'(\w+)\.slice\(([^,]+),\s*([^)]+)\)', r'\1[\2:\3]', codigo_py)

        # Reemplazos generales
        codigo_py = codigo_py.replace("// ", "#")
        codigo_py = codigo_py.replace("Class ", "class ")
        codigo_py = codigo_py.replace(".construct", ".__init__")
        codigo_py = codigo_py.replace("construct(this)", "def __init__(self)")
        codigo_py = codigo_py.replace("super().construct()", "super().__init__()")
        codigo_py = codigo_py.replace("fn ", "def ")
        codigo_py = codigo_py.replace("catch", "except")
        codigo_py = codigo_py.replace("string", "str")
        codigo_py = codigo_py.replace("else if", "elif")
        codigo_py = codigo_py.replace("{", ":")
        codigo_py = codigo_py.replace("}", "")
        codigo_py = codigo_py.replace("\t", "    ")

        # Reemplazo de this → self SOLO dentro de clases
        lineas_finales = []
        dentro_clase = False
        for linea in codigo_py.splitlines():
            if linea.strip().startswith("class "):
                dentro_clase = True
            if dentro_clase:
                linea = linea.replace("this.", "self.")
                linea = linea.replace("this", "self")
            lineas_finales.append(linea)

        codigo_py = "\n".join(lineas_finales)

        print("Código traducido a Python:\n")
        print(codigo_py)

        # Guardar en archivo temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py", mode="w", encoding="utf-8") as tmp:
            tmp.write(codigo_py)
            tmp_path = tmp.name

        print("\n--- Ejecutando en subprocess ---")
        try:
            subprocess.run(["python3", tmp_path])
        finally:
            os.remove(tmp_path)

    def compilar(self):
        pass
