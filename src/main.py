"""
A real-time Bitcoin price tracking application using PyQt6 and CoinMarketCap API.

This module contains the main UI class that handles fetching, processing,
and displaying live Bitcoin price data, including conversions and
performance metrics.
"""

import os
import sys
import json
from pathlib import Path
from requests import Session
from datetime import datetime
from dotenv import load_dotenv
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication
from PyQt6.QtGui import QPixmap


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR.parent / ".env")


class UI(QMainWindow):
    """
    The main window for the Bitcoin Price Tracker application.

    This class manages the user interface, handles the API requests to
    CoinMarketCap, and updates the display labels with real-time data.
    """
    def __init__(self):
        """
        Initializes the main application window.

        Loads the UI from the .ui file, connects the update button's signal,
        and triggers the first price update upon launch.
        """
        super(UI, self).__init__()

        uic.loadUi(BASE_DIR / "main.ui", self)

        self.setWindowTitle("Bitcoin Price Tracker")

        pixmap = QPixmap(str(BASE_DIR / "btc.png"))
        self.pic_label.setPixmap(pixmap)

        self.update_Button.clicked.connect(self.update_price)

        self.update_price()

        self.show()

    def update_price(self):
        """
        Fetches and displays the latest Bitcoin price data from the API.

        Constructs and sends a request to the CoinMarketCap API, parses the
        JSON response, calculates the price in IRR, and updates all relevant
        UI labels with the new information. It also handles potential
        network errors.
        """
        url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"

        parameters = {
            "start": "1",
            "limit": "1",
            "convert": "USD"
        }
        headers = {
            "Accepts": "application/json",
            "X-CMC_PRO_API_KEY": os.getenv("API_KEY")
        }
        session = Session()
        session.headers.update(headers)

        try:
            response = session.get(url, params=parameters)
            data = json.loads(response.text)

            usd_price = f"{data['data'][0]['quote']['USD']['price']:.3f}"
            self.usd_p_label.setText(usd_price)

            irr_price = float(usd_price) * 180000
            self.irr_p_label.setText(str(int(irr_price)))

            day_change = f"{data['data'][0]['quote']['USD']['percent_change_24h']:.2f}"
            self.day_d_label.setText(day_change)

            week_change = f"{data['data'][0]['quote']['USD']['percent_change_7d']:.2f}"
            self.week_d_label.setText(week_change)

            month_change = f"{data['data'][0]['quote']['USD']['percent_change_30d']:.2f}"
            self.month_d_label.setText(month_change)

            time_update = datetime.now().strftime("%H:%M:%S")
            time_update = f"Last Update: {time_update}"
            self.time_label.setText(time_update)

        except (ConnectionError, Timeout, TooManyRedirects) as e:
            print(e)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    UIWindow = UI()
    sys.exit(app.exec())