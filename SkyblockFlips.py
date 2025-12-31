import requests
import sys
import os
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon


class SkyblockApp(QWidget):
    def __init__(self):
        super().__init__()
        self.forge_label = QLabel("🔨 Best forge flip: ", self)
        self.NPC_label = QLabel("📈 Best NPC buy -> BZ sell flips: ", self)
        self.refresh_button = QPushButton("Refresh", self)
        self.forge = QLabel("placeholder", self)
        self.NPC = QLabel("placeholder", self)
        
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Daily Skyblock Flips")
        icon_path = os.path.join(os.path.dirname(__file__), "accessories.png")
        self.setWindowIcon(QIcon(icon_path))

        vbox = QVBoxLayout()

        vbox.addWidget(self.forge_label)
        vbox.addWidget(self.forge)
        vbox.addWidget(self.NPC_label)
        vbox.addWidget(self.NPC)
        vbox.addWidget(self.refresh_button)
        self.refresh_button.clicked.connect(self.help)

        self.setLayout(vbox)

        self.forge_label.setAlignment(Qt.AlignCenter)
        self.NPC_label.setAlignment(Qt.AlignCenter)
        self.forge.setAlignment(Qt.AlignCenter)
        self.NPC.setAlignment(Qt.AlignCenter)

        self.forge_label.setObjectName("forge_label")
        self.NPC_label.setObjectName("NPC_label")
        self.refresh_button.setObjectName("refresh_button")
        self.forge.setObjectName("forge")
        self.NPC.setObjectName("NPC")

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;
            }
            QLabel#forge_label{
                font-size: 30px;
                font-weight: bold;
                background-color: rgba(29, 78, 216, 0.5);
                color: #f8fafc;
                padding: 8px 12px;
                border-radius: 8px;
            }
            QLabel#NPC_label{
                font-size: 30px;
                font-weight: bold;
                background-color: rgba(22, 163, 74, 0.5);
                color: #ecfeff;
                padding: 8px 12px;
                border-radius: 8px;              
            }
            QLabel#forge{
                font-size: 20px;              
            }
            QLabel#NPC{
                font-size: 20px;          
            }
            QPushButton#refresh_button{
                font-size: 20px;
            }
        """)
        self.help()
    
    def get_data(self, urlchange):
        url = f"https://sky.coflnet.com/api/{urlchange}"
        response = requests.get(url)
        data = response.json()
        return data
    
    def help(self):
        self.displayForgeInfo()
        self.displayNPCInfo()

    def displayForgeInfo(self):
        forgeInfo = self.get_data("flip/forge")
        profit = forgeInfo[0]["craftData"]["sellPrice"] - forgeInfo[0]["craftData"]["craftCost"]
        self.forge.setText(f"Item: {forgeInfo[0]['craftData']['itemName']}\nAH price: {forgeInfo[0]['craftData']['sellPrice']:,.2f} coins\nRaw material cost: {forgeInfo[0]['craftData']['craftCost']:,.2f} coins\nProfit: {profit:,.2f} coins")

    def displayNPCInfo(self):
        NPCBZInfo = self.get_data("flip/npc")
        BZInfo = self.get_data("items/bazaar/tags")
        highest = -100
        highestID = 0

        for i in NPCBZInfo:
            for j in BZInfo:
                if i["itemId"] == j:
                    if "profitMargin" in i and i["profitMargin"] > highest:
                        highest = i["profitMargin"]
                        highestID = i["itemId"]

        for k in NPCBZInfo:
            if k["itemId"] == highestID:
                effective = k["profit"] * 640
                self.NPC.setText(f"Item: {k['itemName']}\nNPC price: {k['npcBuyPrice']:,.2f} coins\nBZ sell price: {k['sellPrice']:,.2f} coins\nProfit margin: {highest:,.2f}\nTotal profit (10 stacks): {effective:,.2f} coins")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    daily_app = SkyblockApp()
    daily_app.show()
    sys.exit(app.exec_())
