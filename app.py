from flask import Flask, render_template, request, redirect, url_for
from textblob import TextBlob

app = Flask(__name__)


moods = []

def analyze_sentiment_textblob(text):
    analysis = TextBlob(text)
    return analysis.sentiment.polarity  

def fallback_risk_by_mood(mood):
    mood = mood.lower() if mood else ""
    if mood in ['very sad', 'sad']:
        return "High Risk"
    elif mood == 'neutral':
        return "Normal"
    elif mood == 'happy':
        return "Normal"
    elif mood == 'very happy':
        return "Normal"
    else:
        return "Normal"

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        mood_rating = request.form.get('mood_rating')
        comments = request.form.get('comments')

        sentiment_polarity = None
        mood_risk = "Normal"

        if comments:
            sentiment_polarity = analyze_sentiment_textblob(comments)
            if sentiment_polarity <= 0.1:
                mood_risk = "High Risk"
            elif sentiment_polarity < 0.3:
                mood_risk = "Moderate Risk"
            elif sentiment_polarity < 0.6:
                mood_risk = "Needs Care"
            else:
                mood_risk = "Normal"
        else:
            # No comments: use fallback risk based on mood rating
            mood_risk = fallback_risk_by_mood(mood_rating)

        moods.append({
            'rating': mood_rating,
            'comments': comments,
            'sentiment': sentiment_polarity,
            'risk': mood_risk
        })
        return redirect(url_for('results'))
    return render_template('home.html')

@app.route('/results')
def results():
    return render_template('results.html', moods=moods)

if __name__ == '__main__':
    app.run(debug=True)
