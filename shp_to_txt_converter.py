import shapefile
import tkinter as tk
from tkinter import filedialog, messagebox
import datetime
import os
import sys


def convert_shapefile_to_txt(shp_path, output_path):
    base_path = os.path.splitext(shp_path)[0]
    for ext in [".shp", ".shx", ".dbf"]:
        if not os.path.exists(base_path + ext):
            raise FileNotFoundError(f"Arquivo {base_path + ext} não encontrado.")

    try:
        sf = shapefile.Reader(shp_path, encoding='latin1')
    except Exception as e:
        raise RuntimeError(f"Erro ao ler o shapefile: {e}")

    fields = [field[0] for field in sf.fields[1:]]
    records = sf.records()
    shapes = sf.shapes()

    for expected in ["TEXTFIELD", "NUMFIELD", "DATEFIELD"]:
        if expected not in fields:
            raise ValueError(f"Campo '{expected}' não encontrado no shapefile.")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("* SHAPE TIPO;shpPolygon\n")
        f.write(f"* REGISTROS;{len(records)}\n")

        for i, (record, shape) in enumerate(zip(records, shapes), start=1):
            try:
                text = str(record[fields.index("TEXTFIELD")])
                num = str(record[fields.index("NUMFIELD")])
                date = record[fields.index("DATEFIELD")]

                if isinstance(date, datetime.date):
                    date_str = date.strftime("%d/%m/%Y 00:00:00")
                else:
                    date_str = str(date)

                f.write(f"** REGISTRO;{i}\n")
                f.write(f"** TEXTFIELD;{text}\n")
                f.write(f"** NUMFIELD;{num}\n")
                f.write(f"** DATEFIELD;{date_str}\n")
                f.write(f"** PARTES;{len(shape.parts)}\n")

                for j, part_start in enumerate(shape.parts):
                    part_end = shape.parts[j + 1] if j + 1 < len(shape.parts) else len(shape.points)
                    part_points = shape.points[part_start:part_end]
                    f.write(f"** PARTE;{j + 1}\n")
                    f.write(f"** PONTOS;{len(part_points)}\n")
                    for idx, point in enumerate(part_points, start=1):
                        x, y = point
                        f.write(f"*** {idx:05d};{x};{y};0;01\n")
            except Exception as reg_error:
                print(f"Erro no registro {i}: {reg_error}")


def run_gui():
    root = tk.Tk()
    root.withdraw()
    shp_file = filedialog.askopenfilename(title="Selecione o arquivo SHP", filetypes=[("Shapefiles", "*.shp")])
    if not shp_file:
        return

    base_name = os.path.splitext(os.path.basename(shp_file))[0]
    output_file = os.path.join(os.path.dirname(shp_file), f"{base_name}.txt")

    try:
        convert_shapefile_to_txt(shp_file, output_file)
    except Exception as e:
        messagebox.showerror("Erro", str(e))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        shp_file = sys.argv[1]
        if not os.path.exists(shp_file):
            print(f"Arquivo {shp_file} não encontrado.")
            sys.exit(1)
        base_name = os.path.splitext(os.path.basename(shp_file))[0]
        output_file = os.path.join(os.path.dirname(shp_file), f"{base_name}.txt")
        try:
            convert_shapefile_to_txt(shp_file, output_file)
        except Exception as e:
            print(f"Erro: {e}")
            sys.exit(1)
    else:
        run_gui()
