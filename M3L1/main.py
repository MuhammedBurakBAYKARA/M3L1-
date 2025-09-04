from flask import Flask
import random

app = Flask(__name__)
facts_list = ["Sosyal ağların olumlu ve olumsuz yanları vardır ve bu platformları kullanırken her ikisinin de farkında olmalıyız.", 
              "2019'da yapılan bir araştırmaya göre, insanların %60'ından fazlası akıllı telefonlarındaki iş mesajlarına işten ayrıldıktan sonraki 15 dakika içinde yanıt veriyor.",
              "Teknolojik bağımlılıktan mustarip olan çoğu kişi, kendilerini şebeke kapsama alanı dışında bulduklarında veya cihazlarını kullanamadıkları zaman yoğun stres yaşarlar."]

@app.route("/")
def hello_world():
    return '''<h1> Merhaba bu sayfa rastgele gerçeklikler içeriyor </h1>
                <a href = "/random_facts">Rastgele bir gerçeği görüntüle <a>
            '''

@app.route("/colaturka")
def hello_burak():
    return "<p>Hello, Burak!</p>"

@app.route("/random_facts")
def hello_user():
    return f'<p>{random.choice(facts_list)}</p>'

app.run(debug=True)