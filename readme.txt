실행파일
Crawler test.py

실행전 필요 설치

pip install mysql-connector-python selenium webdriver-manager beautifulsoup4 konlpy nltk scikit-learn numpy

불용어

import nltk
nltk.download('stopwords')

mysql 준비

CREATE DATABASE news_db DEFAULT CHARACTER SET utf8mb4;

USE news_db;

CREATE TABLE news_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(500),
    link VARCHAR(500),
    category VARCHAR(50)
);

CREATE TABLE keywords_links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    keyword VARCHAR(100),
    link VARCHAR(500),
    category VARCHAR(50)
);


실행방법

python "Crawler test.py"
