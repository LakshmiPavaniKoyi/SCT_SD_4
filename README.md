# 📦 Product Information Web Scraper

A Python-based web scraping application that extracts product information such as **product names, prices, ratings, and availability** from the **Books to Scrape** practice e-commerce website and stores the data in a structured **CSV** file.

This project demonstrates the use of Python for web scraping, HTML parsing, data processing, and CSV file generation.

---

## ✨ Features

- Scrapes product details from an online e-commerce website
- Extracts:
  - 📖 Product Name
  - 💷 Product Price
  - ⭐ Product Rating
  - 📦 Availability
- Automatically scrapes multiple pages
- Saves extracted data to a CSV file
- Handles network-related exceptions
- Clean, modular, and well-commented code

---

## 🛠️ Technologies Used

- Python 3
- Requests
- BeautifulSoup4
- Pandas
- lxml

---

## 📁 Project Structure

```
SCT_SD_4/
│── scraper.py
│── requirements.txt
│── README.md
│── products.csv
└── screenshots/
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/SCT_SD_4.git
cd SCT_SD_4
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python scraper.py
```

---

## 📊 Sample Output

| Product Name         | Price  | Rating | Availability  |
|----------------------|--------|--------|---------------|
| A Light in the Attic | £51.77 | 3      | In stock      |
| Tipping the Velvet   | £53.74 | 1      | In stock      |

The extracted data is saved as **products.csv**.

---

## 📷 Screenshots

### Terminal Output

![Terminal Output](screenshots/terminal_output1.png)
![Terminal Output](screenshots/terminal_output2.png)


## 📚 Concepts Covered

- Web Scraping
- HTTP Requests
- HTML Parsing
- BeautifulSoup
- Data Extraction
- CSV File Handling
- Exception Handling
- Python Functions
- Pandas DataFrame

---

## 🔮 Future Improvements

- Export data to Excel and JSON
- Add product categories
- Download product images
- Store data in a database
- Build a GUI
- Schedule automatic scraping

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Pavani Koyi**

Software Development Intern