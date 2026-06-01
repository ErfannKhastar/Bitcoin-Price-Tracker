# Bitcoin Price Tracker (PyQt6)

A real-time desktop application that fetches and displays the latest price of Bitcoin using the CoinMarketCap API. The application features a clean, simple interface built with Python and PyQt6. It shows the current price in both US Dollars (USD) and Iranian Rial (IRR), along with key performance metrics like percentage change over the last day, week, and month.

<p align="center">
  <img src="./Screenshot.png" alt="App Screenshot" width="300"/>
</p>

---

## Features

-   **Live Bitcoin Price**: Displays the most up-to-date price of Bitcoin in USD.
-   **Local Currency Conversion**: Automatically converts the USD price to Iranian Rial (IRR) based on a pre-defined exchange rate.
-   **Performance Metrics**: Tracks and displays the percentage price change over the last 24 hours, 7 days, and 30 days.
-   **Manual Refresh**: Includes an "Update!" button that allows the user to manually fetch the latest data from the API at any time.
-   **Update Timestamp**: Shows the exact time of the last successful data fetch, so you always know how current the information is.
-   **Secure API Key Handling**: Manages the secret CoinMarketCap API key securely using a `.env` file to keep it out of the source code.

---

## Technologies Used

-   **Application Logic**: **Python 3**
-   **Graphical User Interface (GUI)**: **PyQt6**
-   **API Communication**: **requests** library for making HTTP requests.
-   **Data Source**: **CoinMarketCap API** for cryptocurrency data.
-   **Environment Variable Management**: **python-dotenv** for securely loading credentials.

---

## Prerequisites

Before running the application, you will need:
-   **Python 3.x**
-   **A CoinMarketCap API Key.**

---

## How to Set Up and Run the Project

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Get a CoinMarketCap API Key
-   Go to the [CoinMarketCap API website](https://coinmarketcap.com/api/).
-   Sign up for a free (or paid) plan to receive your personal API key.
-   Copy the API key.

### 3. Set Up Your Environment File
This project uses a `.env` file to securely store your API key.

-   In the root directory of the project, create a new file named `.env`.
-   Add the following line to this file, replacing `YOUR_COINMARKETCAP_API_KEY` with the key you copied in the previous step:

```env
# .env file
API_KEY=YOUR_COINMARKETCAP_API_KEY
```

### 4. Install Dependencies
It is highly recommended to create and use a Python virtual environment.
```bash
# Create and activate a virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate    # On Windows
```
Install the required Python packages:
```bash
pip install PyQt6 requests python-dotenv
```
You can also create a `requirements.txt` file with these package names and run `pip install -r requirements.txt`.

### 5. Add Required Assets
Make sure you have an image file named `images.png` (for the Bitcoin logo) in the same directory as `main.py`.

### 6. Run the Application
Once all the setup steps are complete, run the main script from your terminal:
```bash
python main.py
```

---

## How It Works

The application's logic is contained in `main.py`. Upon launch, and whenever the "Update!" button is clicked, the `update_price` function is executed. This function constructs a request to the CoinMarketCap API, including the secret API key loaded from the `.env` file.

After receiving a successful JSON response, the application parses the data to extract the Bitcoin price in USD and its percentage changes. It then calculates the price in IRR using a hardcoded exchange rate. Finally, it updates all the corresponding `QLabel` widgets in the UI to display the new information.