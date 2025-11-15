from flask import Flask, render_template, request
from datetime import datetime 
app= Flask(__name__)

@app.get("/")    
def home(): 
    nom= request.args.get("nom","alex")
    return "salut "+nom
#    return render_template("hello.html")
    
@app.get("/bonjour/<nom>") 
def bonjour(nom): 
    return render_template("hello.html", 
                           prenom=nom, 
                           cours=["Flask"], 
                           aujourdhui=datetime.now()) 
@app.get("/a-propos")
def a_propos() :
    return render_template("a_propos.html")


if __name__ == "__main__": 
    app.run(debug=True) 