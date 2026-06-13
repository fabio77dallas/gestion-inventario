import sys
import json
import urllib.request
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from inventario_ui import Ui_Inventario

class InventarioApp(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Inventario()
        self.ui.setupUi(self)
        
        self.archivo_datos = "inventario.json"
        self.tasa_bcv = 587.40  # Valor por si no hay conexion
        
        # obtener la tasa bcv del dia
        self.obtener_tasa_bcv()
        
        # esto conecta los botones con sus funciones logicas respectivas 
        self.ui.btn_agregar.clicked.connect(self.agregar_producto)
        self.ui.btn_eliminar.clicked.connect(self.eliminar_producto)
        
        # Conexiones de la funcion de sumar y restar stock
        self.ui.btn_sumar.clicked.connect(lambda: self.alterar_stock(operacion="sumar"))
        self.ui.btn_restar.clicked.connect(lambda: self.alterar_stock(operacion="restar"))
        
        # cargar inventario desde el archivo json
        self.cargar_datos()

    def obtener_tasa_bcv(self):
        try:
            url = "https://open.er-api.com/v6/latest/USD"
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                data = json.loads(response.read().decode())
                if 'rates' in data and 'VES' in data['rates']:
                    self.tasa_bcv = float(data['rates']['VES'])
                    self.ui.lbl_tasa_bcv.setText(f"Tasa Oficial del Día: {self.tasa_bcv:.2f} Bs./USD")
                    return
            raise Exception("Error de respuesta")
        except Exception:
            self.tasa_bcv = 587.40  
            self.ui.lbl_tasa_bcv.setText(f"Tasa BCV (Modo Local / Servidor Oficial): {self.tasa_bcv:.2f} Bs./USD")

    def agregar_producto(self):
        nombre = self.ui.input_producto.text().strip()
        precio_usd = self.ui.input_precio.text().strip()
        cantidad = self.ui.input_cantidad.text().strip()

        if not nombre or not precio_usd or not cantidad:
            QMessageBox.warning(self, "Campos Vacíos", "Por favor, completa todos los campos principales.")
            return

        try:
            val_usd = float(precio_usd)
            int(cantidad)
        except ValueError:
            QMessageBox.critical(self, "Error de Formato", "El Precio debe ser un número y el Stock un entero.")
            return

        precio_bs = val_usd * self.tasa_bcv

        row_position = self.ui.tabla.rowCount()
        self.ui.tabla.insertRow(row_position)
        self.ui.tabla.setItem(row_position, 0, QTableWidgetItem(nombre))
        self.ui.tabla.setItem(row_position, 1, QTableWidgetItem(f"${val_usd:.2f}"))
        self.ui.tabla.setItem(row_position, 2, QTableWidgetItem(f"{precio_bs:.2f} Bs."))
        self.ui.tabla.setItem(row_position, 3, QTableWidgetItem(cantidad))

        self.ui.input_producto.clear()
        self.ui.input_precio.clear()
        self.ui.input_cantidad.clear()
        self.guardar_datos()

    def alterar_stock(self, operacion):
        # esto verifica si hay algo seleccionado en la tabla, si no mostrara un mensaje de error
        fila_seleccionada = self.ui.tabla.currentRow()
        if fila_seleccionada == -1:
            QMessageBox.warning(self, "Selección Requerida", "Por favor, haz clic sobre el producto que deseas modificar.")
            return

        # ve la cantidad que se quiere modificar, si no hay nada o es menor a 0 da error
        cantidad_modificar_texto = self.ui.input_modificar.text().strip()
        if not cantidad_modificar_texto:
            QMessageBox.warning(self, "Cantidad Requerida", "Escribe el número de unidades a modificar.")
            return

        try:
            unidades_cambio = int(cantidad_modificar_texto)
            if unidades_cambio <= 0:
                raise ValueError()
        except ValueError:
            QMessageBox.critical(self, "Error de Formato", "Ingresa una cantidad entera positiva (Ej: 1, 5, 10).")
            return

        # lee el stock que tiene actualmente 
        stock_actual = int(self.ui.tabla.item(fila_seleccionada, 3).text())

        # hace la operacion matematica correspondiente
        if operacion == "sumar":
            nuevo_stock = stock_actual + unidades_cambio
        elif operacion == "restar":
            nuevo_stock = stock_actual - unidades_cambio
            if nuevo_stock < 0:
                QMessageBox.critical(self, "Stock Insuficiente", "No puedes dejar el stock en números negativos.")
                return

        # actualiza la tabla y guarda esos datos en el archivo json 
        self.ui.tabla.setItem(fila_seleccionada, 3, QTableWidgetItem(str(nuevo_stock)))
        self.ui.input_modificar.clear()
        self.guardar_datos()

    def eliminar_producto(self):
        fila_seleccionada = self.ui.tabla.currentRow()
        if fila_seleccionada == -1:
            QMessageBox.warning(self, "Selección Requerida", "Por favor, selecciona una fila.")
            return
        self.ui.tabla.removeRow(fila_seleccionada)
        self.guardar_datos()

    def guardar_datos(self):
        datos = []
        for row in range(self.ui.tabla.rowCount()):
            datos.append({
                "nombre": self.ui.tabla.item(row, 0).text(),
                "precio_usd": self.ui.tabla.item(row, 1).text().replace("$", ""),
                "cantidad": self.ui.tabla.item(row, 3).text()
            })
        with open(self.archivo_datos, "w") as f:
            json.dump(datos, f, indent=4)

    def cargar_datos(self):
        try:
            with open(self.archivo_datos, "r") as f:
                datos = json.load(f)
                for prod in datos:
                    row = self.ui.tabla.rowCount()
                    self.ui.tabla.insertRow(row)
                    val_usd = float(prod["precio_usd"])
                    precio_bs = val_usd * self.tasa_bcv
                    self.ui.tabla.setItem(row, 0, QTableWidgetItem(prod["nombre"]))
                    self.ui.tabla.setItem(row, 1, QTableWidgetItem(f"${val_usd:.2f}"))
                    self.ui.tabla.setItem(row, 2, QTableWidgetItem(f"{precio_bs:.2f} Bs."))
                    self.ui.tabla.setItem(row, 3, QTableWidgetItem(prod["cantidad"]))
        except FileNotFoundError:
            pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = InventarioApp()
    ventana.show()
    sys.exit(app.exec_())