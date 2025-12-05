"""from flask import Flask, render_template
import requests
import json

app = Flask(__name__)
def get_meme():
    # sr = "/wholesomememes"
    # url = "https://meme.api.herokuapp.com/gimme" + sr
    url = "https://meme-api.herokuapp.com/gimme"
    response = json.loads(requests.request("GET", url).text)
    meme_large = response["preview"][-2]
    subreddit = response["subreddit"]
    return meme_large, subreddit

@app.route("/")
def index():
    meme-pic,subreddit = get_meme()
    return render_template("meme_index.html", meme_pic= meme_pic, subreddit=subreddit)
 
app.run(host="0.0.0.0", port=5001)	"""


from flask import Flask, render_template
import requests
import json

app = Flask(__name__)

"""def get_meme():
   http://127.0.0.1:5001
   url = "https://meme-api.herokuapp.com/gimme"
   response = json.loads(requests.get(url).text)
    
   meme_large = response["preview"][-2]   # image
   subreddit = response["subreddit"]      # subreddit name
    
   return meme_large, subreddit"""

def get_meme():
    meme_pic = "https://i.imgflip.com/1bij.jpg"  # example meme
    subreddit = "funny"
    return meme_pic, subreddit

@app.route("/")
def index():
    meme_pic, subreddit = get_meme()
    return render_template("meme_index.html", meme_pic=meme_pic, subreddit=subreddit)


app.run(host="0.0.0.0", port=5001, debug=True)





