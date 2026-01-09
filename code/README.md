# Image Labels Generator using AWS Rekognition

## 📌 Project Overview

This project is a cloud-based image analysis system that uses **Amazon Rekognition** to detect and generate labels from images stored in **Amazon S3**. The system analyzes an image and returns detected objects along with their confidence scores.

This project demonstrates practical usage of **AWS AI services**, **cloud storage**, **IAM security**, and **Python automation**, making it a strong resume-ready cloud project.

---

## 🏗️ Architecture Explanation

1. An image is uploaded to an **Amazon S3 bucket**.
2. A **Python application** accesses the image using AWS SDK (**boto3**).
3. **IAM** provides secure authentication and permissions.
4. **Amazon Rekognition** analyzes the image and detects labels.
5. The detected labels and confidence scores are displayed in the terminal.

```
Image → Amazon S3 → IAM → Amazon Rekognition → Python (boto3) → Output
```

---

## ☁️ AWS Services Used

* **Amazon S3** – Stores input images
* **Amazon Rekognition** – Detects image labels using AI
* **AWS IAM** – Manages permissions and secure access
* **AWS CLI** – Configures credentials and interacts with AWS

---

## 🛠️ Technologies Used

* Python 3
* boto3 (AWS SDK for Python)
* Visual Studio Code
* AWS Free Tier

---

## ▶️ Steps to Run the Project

### 1️⃣ Prerequisites

* AWS Account
* Python installed
* AWS CLI configured
* boto3 installed

```bash
pip install boto3
```

### 2️⃣ Upload Image to S3

* Create an S3 bucket
* Upload an image (example: `laptop.jpg`)

### 3️⃣ Configure AWS Credentials

```bash
aws configure
```

Provide:

* Access Key
* Secret Key
* Region (example: `ap-south-1`)

### 4️⃣ Run the Python Script

```bash
python detect_labels.py
```

---

## 📊 Sample Output

Detected labels:

```
Computer : 100.00%
Electronics : 100.00%
Laptop : 100.00%
PC : 100.00%
Computer Hardware : 79.27%
Computer Keyboard : 79.27%
Hardware : 79.27%
```

📸 *(Attach screenshot of terminal output here)*

---

## ⭐ Resume Value

* Demonstrates hands-on experience with **AWS AI services**
* Shows real-world **cloud + Python integration**
* Highlights understanding of **IAM security and cloud architecture**

---

## 📌 Future Enhancements

* Draw bounding boxes on detected objects
* Build a web interface using Flask
* Trigger analysis automatically using AWS Lambda

---

## 👩‍💻 Author

**Maha**

Cloud & Python Enthusiast
