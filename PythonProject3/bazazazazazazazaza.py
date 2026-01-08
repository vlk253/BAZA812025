from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

#.._URI gdje je cijeli string sa svim ovim ispod?
app.config['MYSQL_HOST'] = 'localhost' #ip adresa 127.0.0.1 najvjv ili localhost
app.config['MYSQL_USER'] = 'blagajnik'
app.config['MYSQL_PASSWORD'] = 'blagajnik'
app.config['MYSQL_DB'] = 'trgovina'
app.config["MYSQL_AUTOCOMMIT"]=False #većinom to, znnači da uvijeik mora bit COMMIT ILI ROLLBACLK

mysql=MySQL(app)

#izbacit će error, treba u metalink napisat /artikl jer ga tako nađe i onda se spoji GENIJALNOOOOO
@app.route('/artikl', methods=['GET'])
def get_artikl():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM artikl")
    res=cur.fetchall()
    print(res)
    cur.close() #sve sto otvorimo moramo i zatvoritiitititiitit
    return jsonify(res)

@app.route('/dodaj_artikl', methods=['GET'])
def dodaj_artikl():
    id=150
    naziv='kiseli kupus'
    cijena=100
    cur=mysql.connection.cursor()
    cur.execute('INSERT INTO artikl(id, naziv, cijena) VALUES (%s, %s, %s)', (id,naziv,cijena))
    mysql.connection.commit() #moramo uvijek i komitata jer je automatski iskljucenoooo
    cur.close()
    return jsonify({"status":"ok"}) #svaka funckija mora imat neki return

app.route('/call_obracun', methods=['POST'])
def call_obracun():
    data=request.form
    p_par=data['p_par']

    cur=mysql.connection.cursor()
    cur.callproc('obracun', [p_par, 0, 0])
    cur.execute('SELECT @obracun_1')
    p_out=cur.fetchone()
    #commit
    return jsonify({"status":"ok","p_out":p_out})


#za neke dugacke izvjestaje su POGLEDI da ne pišemo cijeli kod u pythonu već samo pozivamo 

if __name__=='__main__':
    app.run(debug=True, port=8000)
