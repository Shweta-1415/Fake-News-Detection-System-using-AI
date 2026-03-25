from flask import Flask, jsonify, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split


import requests
from bs4 import BeautifulSoup

# Function to extract information from the provided URL
import requests
from bs4 import BeautifulSoup

import requests
from bs4 import BeautifulSoup

def extract_info(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 " +
                          "(KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        title = soup.title.string.strip() if soup.title else 'No title found'
        print(f"Title: {title}")

        info_parts = []
        for p in soup.find_all('p'):
            text = p.get_text().strip()
            print(text)
            info_parts.append(text)

        info = ' '.join(info_parts)
        return info

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

# Example usage
# url = 'https://www.yahoo.com/news/johnson-remove-george-washington-statue-212600977.html'  # Replace with your URL
# extract_info(url)


app = Flask(__name__)

tfvect = TfidfVectorizer(stop_words='english', max_df=0.7)
loaded_model = pickle.load(open('model.pkl', 'rb'))
dataframe = pd.read_csv('news.csv')
x = dataframe['text']
y = dataframe['label']
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=0)

def fake_news_det(news):
    tfid_x_train = tfvect.fit_transform(x_train)
    tfid_x_test = tfvect.transform(x_test)
    input_data = [news]
    vectorized_input_data = tfvect.transform(input_data)
    prediction = loaded_model.predict(vectorized_input_data)
    return prediction

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        message = request.form['message']
        pred = fake_news_det(message)
        print(pred)
        return render_template('index.html', prediction=pred)
    else:
        return render_template('index.html', prediction="Something went wrong")

@app.route('/fetch',methods=['GET','POST'])
def fetch():
    # url = request.args.get('url')

    url = request.form.get('url') 

    print(f"url is : {url}")
    if not url:
        return "URL parameter is missing", 400
    
    info = extract_info(url)
    if info is None:
        return "Failed to fetch data from the URL", 500

    # return jsonify({"info": info})

    return info

if __name__ == '__main__':
    app.run(debug=True)