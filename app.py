from flask import Flask, render_template #importação do flask e função para renderizar arquivos HTML
import mysql.connector #conexão com MYSQL

app = Flask(__name__)

def get_connection(): #função de conexão com o banco de dados
    return mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='senha',
        database='helpdesk'
    )

@app.route('/') #rota principal 
    def index():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True) # cria cursor para execução de consultas e retorna os resultados como dicionários
        cursor.execute('SELECT status, COUNT(*) as total FROM chamados GROUP BY status') #conta quantos chamados existem
        stats = cursor.fetchall()
        cursor.execute('SELECT COUNT(*) as total FROM chamados')
        total = cursor.fetchone()['total']
        conn.close()
        return render_template('index.html', stats=stats, total=total)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')