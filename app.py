from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    nama_user = None  # Default jika belum ada input
    
    if request.method == 'POST':
        # Mengambil data dari input HTML yang name-nya 'input_nama'
        nama_user = request.form.get('input_nama')
    
    # Kirim variabel 'nama_user' ke dalam template dengan label 'nama'
    return render_template('index.html', nama=nama_user)

if __name__ == '__main__':
    app.run(debug=True)