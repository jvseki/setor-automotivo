from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def criar_tabelas():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

  
    c.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT,
            veiculo TEXT
        )
    ''')


    c.execute('''
        CREATE TABLE IF NOT EXISTS servicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            preco REAL
        )
    ''')


    c.execute('''
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            data TEXT,
            servico_id INTEGER,
            FOREIGN KEY (cliente_id) REFERENCES clientes (id),
            FOREIGN KEY (servico_id) REFERENCES servicos (id)
        )
    ''')

    conn.commit()
    conn.close()

criar_tabelas()



@app.route('/')
def index():
    return render_template('index.html')



@app.route('/clientes')
def clientes():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM clientes')
    dados = c.fetchall()
    conn.close()
    return render_template('clientes.html', clientes=dados)

@app.route('/add_cliente', methods=['POST'])
def add_cliente():
    nome = request.form['nome']
    telefone = request.form['telefone']
    veiculo = request.form['veiculo']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('INSERT INTO clientes (nome, telefone, veiculo) VALUES (?, ?, ?)',
              (nome, telefone, veiculo))
    conn.commit()
    conn.close()
    return redirect(url_for('clientes'))

@app.route('/editar_cliente/<int:id>', methods=['GET', 'POST'])
def editar_cliente(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    if request.method == 'POST':
        nome = request.form['nome']
        telefone = request.form['telefone']
        veiculo = request.form['veiculo']
        c.execute('UPDATE clientes SET nome=?, telefone=?, veiculo=? WHERE id=?',
                  (nome, telefone, veiculo, id))
        conn.commit()
        conn.close()
        return redirect(url_for('clientes'))
    else:
        c.execute('SELECT * FROM clientes WHERE id=?', (id,))
        cliente = c.fetchone()
        conn.close()
        return render_template('editar_cliente.html', cliente=cliente)



@app.route('/servicos')
def servicos():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM servicos')
    dados = c.fetchall()
    conn.close()
    return render_template('servicos.html', servicos=dados)

@app.route('/add_servico', methods=['POST'])
def add_servico():
    descricao = request.form['descricao']
    preco = request.form['preco']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('INSERT INTO servicos (descricao, preco) VALUES (?, ?)',
              (descricao, preco))
    conn.commit()
    conn.close()
    return redirect(url_for('servicos'))

@app.route('/editar_servico/<int:id>', methods=['GET', 'POST'])
def editar_servico(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    if request.method == 'POST':
        descricao = request.form['descricao']
        preco = request.form['preco']
        c.execute('UPDATE servicos SET descricao=?, preco=? WHERE id=?',
                  (descricao, preco, id))
        conn.commit()
        conn.close()
        return redirect(url_for('servicos'))
    else:
        c.execute('SELECT * FROM servicos WHERE id=?', (id,))
        servico = c.fetchone()
        conn.close()
        return render_template('editar_servico.html', servico=servico)


@app.route('/agendamentos')
def agendamentos():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        SELECT agendamentos.id, clientes.nome, servicos.descricao, agendamentos.data
        FROM agendamentos
        JOIN clientes ON agendamentos.cliente_id = clientes.id
        JOIN servicos ON agendamentos.servico_id = servicos.id
    ''')
    dados = c.fetchall()
    c.execute('SELECT id, nome FROM clientes')
    clientes = c.fetchall()
    c.execute('SELECT id, descricao FROM servicos')
    servicos = c.fetchall()
    conn.close()
    return render_template('agendamentos.html', agendamentos=dados,
                           clientes=clientes, servicos=servicos)

@app.route('/add_agendamento', methods=['POST'])
def add_agendamento():
    cliente_id = request.form['cliente']
    servico_id = request.form['servico']
    data = request.form['data']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('INSERT INTO agendamentos (cliente_id, servico_id, data) VALUES (?, ?, ?)',
              (cliente_id, servico_id, data))
    conn.commit()
    conn.close()
    return redirect(url_for('agendamentos'))

@app.route('/editar_agendamento/<int:id>', methods=['GET', 'POST'])
def editar_agendamento(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    if request.method == 'POST':
        cliente_id = request.form['cliente']
        servico_id = request.form['servico']
        data = request.form['data']
        c.execute('UPDATE agendamentos SET cliente_id=?, servico_id=?, data=? WHERE id=?',
                  (cliente_id, servico_id, data, id))
        conn.commit()
        conn.close()
        return redirect(url_for('agendamentos'))
    else:
        c.execute('SELECT * FROM agendamentos WHERE id=?', (id,))
        agendamento = c.fetchone()
        c.execute('SELECT id, nome FROM clientes')
        clientes = c.fetchall()
        c.execute('SELECT id, descricao FROM servicos')
        servicos = c.fetchall()
        conn.close()
        return render_template('editar_agendamento.html',
                               agendamento=agendamento,
                               clientes=clientes,
                               servicos=servicos)


if __name__ == '__main__':
    app.run(debug=True)
