# 💊 PharmaSys - Pharmacy Management System
[![GitHub forks](https://img.shields.io/github/forks/SamithaAthurupana/PharmaSys?style=for-the-badge&color=orange)](https://github.com/SamithaAthurupana/PharmaSys/network)
[![GitHub stars](https://img.shields.io/github/stars/SamithaAthurupana/PharmaSys?style=for-the-badge&color=gold)](https://github.com/SamithaAthurupana/PharmaSys/stargazers)

**PharmaSys** is a modern, web-based solution designed to replace manual bookkeeping in pharmacies. It streamlines daily operations by integrating inventory management, sales tracking, and employee administration into a single central platform.

---

## 🌟 Key Features
* **📦 Inventory & Stock Control:** Manage drug records (Insert/Edit/Delete) with automated reorder levels and expiration date tracking.
* **🛒 Point of Sale (POS):** Efficient billing module to process sales and print detailed customer receipts.
* **👥 Employee Management:** Track attendance, manage shifts, and control account permissions.
* **🚚 Supplier Tracking:** Maintain purchase history and detailed supplier information.
* **📊 Analytics Dashboard:** Generate detailed reports on sales and inventory performance for pharmacy owners.

## 🛠️ Technical Design
PharmaSys follows a **3-Tier Layered Architecture** to ensure scalability and maintainability:

| Element | Technology |
| :--- | :--- |
| **Frontend** | HTML, CSS, JavaScript (Responsive Web Interface) |
| **Backend** | Python (FastAPI)  |
| **Database** | MySQL  |
| **Management** | SQL Server Management Studio (SSMS) 22 |

## ⚙️ Setup & Credentials
To get this project running locally for development or testing:

### 1. Database Setup
Ensure you have **MySQL** and **SSMS 22** installed. Use the following credentials for administrative access:
* **Server Authentication:** SQL Server Authentication
* **Admin Username:** `admin`
* **Password:** `admin123`

### 2. Installation
1.  **Fork** the repository and clone it:
    ```bash
    git clone [https://github.com/SamithaAthurupana/PharmaSys.git](https://github.com/SamithaAthurupana/PharmaSys.git)
    ```
2.  **Database Migration:** Import the SQL scripts from the `/database` folder into your MySQL server.
3.  **Backend Setup:** Install dependencies for the FastAPI backend.
    ```bash
    pip install fastapi uvicorn
    ```
4.  **Run Application:** Start the local server to access the web interface.

## 📅 Project Roadmap
* **Phase 1:** Analysis & UI Wireframing (Completed).
* **Phase 2:** Core Development (POS & Inventory).
* **Phase 3:** Full System Integration & Documentation.
* **Phase 4:** Final Delivery & Presentation.

---

## 🤝 Contributing
We welcome contributions! If you have ideas for AI-driven analytics or online ordering (currently out of scope), feel free to fork and submit a PR.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/NewFeature`)
3. Commit Changes (`git commit -m 'Add NewFeature'`)
4. Push to Branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

## 🎓 Credits
Developed by **Group 05** - Clarke International Institute.
Supervisor: Mr. Sushain Dilishan.
