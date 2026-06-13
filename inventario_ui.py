# inventario_ui.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QAbstractItemView)
from PyQt5.QtCore import Qt

class Ui_Inventario(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(750, 520)
        Form.setWindowTitle("Sistema Gestor de Inventario (Multimoneda)")
        Form.setStyleSheet("""
            QWidget { background-color: #f5f6fa; font-family: 'Segoe UI', Arial; font-size: 11pt; }
            QLabel { font-weight: bold; color: #2f3640; }
            QLineEdit { padding: 6px; border: 1px solid #dcdde1; border-radius: 4px; background-color: white; }
            QPushButton { background-color: #00a8ff; color: white; font-weight: bold; border-radius: 4px; padding: 8px; }
            QPushButton:hover { background-color: #0097e6; }
            QPushButton#btn_eliminar { background-color: #e84118; }
            QPushButton#btn_eliminar:hover { background-color: #c23616; }
            QPushButton#btn_restar { background-color: #e67e22; }
            QPushButton#btn_restar:hover { background-color: #d35400; }
            QTableWidget { background-color: white; border: 1px solid #dcdde1; gridline-color: #dcdde1; }
            QLabel#lbl_tasa { color: #44bd32; font-size: 12pt; }
        """)

        self.main_layout = QVBoxLayout(Form)
        self.main_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout.setSpacing(12)

        # tasa del dolar
        self.lbl_tasa_bcv = QLabel("Buscando tasa oficial BCV...")
        self.lbl_tasa_bcv.setObjectName("lbl_tasa")
        self.main_layout.addWidget(self.lbl_tasa_bcv)

        # añadir productos
        self.layout_formulario = QHBoxLayout()
        
        self.lbl_producto = QLabel("Producto:")
        self.input_producto = QLineEdit()
        self.input_producto.setPlaceholderText("Ej: Monitor")
        
        self.lbl_precio = QLabel("Precio ($):")
        self.input_precio = QLineEdit()
        self.input_precio.setPlaceholderText("Ej: 120")
        
        self.lbl_cantidad = QLabel("Stock Inicial:")
        self.input_cantidad = QLineEdit()
        self.input_cantidad.setPlaceholderText("Ej: 5")

        self.layout_formulario.addWidget(self.lbl_producto)
        self.layout_formulario.addWidget(self.input_producto)
        self.layout_formulario.addWidget(self.lbl_precio)
        self.layout_formulario.addWidget(self.input_precio)
        self.layout_formulario.addWidget(self.lbl_cantidad)
        self.layout_formulario.addWidget(self.input_cantidad)
        
        self.main_layout.addLayout(self.layout_formulario)

        # modificar el stock
        self.layout_modificar_stock = QHBoxLayout()
        
        self.lbl_modificar = QLabel("Modificar Stock por:")
        self.input_modificar = QLineEdit()
        self.input_modificar.setPlaceholderText("Ej: 1")
        self.input_modificar.setFixedWidth(80)
        
        self.btn_sumar = QPushButton("Aumentar Stock (+)")
        self.btn_restar = QPushButton("Disminuir Stock (-)")
        self.btn_restar.setObjectName("btn_restar")
        
        self.layout_modificar_stock.addWidget(self.lbl_modificar)
        self.layout_modificar_stock.addWidget(self.input_modificar)
        self.layout_modificar_stock.addWidget(self.btn_sumar)
        self.layout_modificar_stock.addWidget(self.btn_restar)
        self.layout_modificar_stock.addStretch() # pone los elementos para el lado izquierdo
        
        self.main_layout.addLayout(self.layout_modificar_stock)

        # botones de accion
        self.layout_botones = QHBoxLayout()
        self.btn_agregar = QPushButton("Agregar Nuevo Producto")
        self.btn_eliminar = QPushButton("Eliminar Producto por Completo")
        self.btn_eliminar.setObjectName("btn_eliminar")
        
        self.layout_botones.addWidget(self.btn_agregar)
        self.layout_botones.addWidget(self.btn_eliminar)
        self.main_layout.addLayout(self.layout_botones)

        # tabla de inventario
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["Nombre del Producto", "Precio ($)", "Precio (Bs. BCV)", "Stock"])
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tabla.setEditTriggers(QAbstractItemView.NoEditTriggers)
        
        header = self.tabla.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        
        self.main_layout.addWidget(self.tabla)