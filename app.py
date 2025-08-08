from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'YOUR_SECRET_KEY_HERE'  # Change this to a strong secret!

VALID_USERNAME = 'Cipher_Master.907x'
VALID_PASSWORD = 'P@ssw0rd!9x^eT7$uL2#oM*Ya&z3Qv+Rw'

def encode_message_to_code(message):
    symbol_map = {
        'a': '@', 'b': '8', 'c': '(', 'd': '|)', 'e': '3',
        'f': '#', 'g': '9', 'h': '#', 'i': '!', 'j': '_|',
        'k': '|<', 'l': '1', 'm': '/\\/\\', 'n': '|\\|', 'o': '0',
        'p': '|D', 'q': '(,)', 'r': '2', 's': '$', 't': '+',
        'u': '(_)', 'v': '\\/', 'w': '\\/\\/', 'x': '%', 'y': '`/',
        'z': '7'
    }
    result = ''
    for ch in message.lower():
        result += symbol_map.get(ch, ch)
    return result

def decode_code_to_message(code):
    reverse_map = {
        '@': 'a', '8': 'b', '(': 'c', '|)': 'd', '3': 'e',
        '#': 'h', '!': 'i', '_|': 'j', '|<': 'k', '1': 'l',
        '/\\/\\': 'm', '|\\|': 'n', '0': 'o', '|D': 'p', '(,)': 'q',
        '2': 'r', '$': 's', '+': 't', '(_)': 'u', '\\/': 'v',
        '\\/\\/': 'w', '%': 'x', '`/': 'y', '7': 'z'
    }

    decoded = ''
    i = 0
    while i < len(code):
        found = False
        # Try to match 4,3,2,1 length chunks in reverse_map
        for length in (4, 3, 2, 1):
            if i + length <= len(code):
                chunk = code[i:i+length]
                if chunk in reverse_map:
                    decoded += reverse_map[chunk]
                    i += length
                    found = True
                    break
        if not found:
            decoded += code[i]
            i += 1
    return decoded

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('tool'))
        else:
            error = 'Invalid username or password'
    return render_template('login.html', error=error)

@app.route('/tool', methods=['GET', 'POST'])
def tool():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    output = ''
    input_text = ''
    mode = 'encode'

    if request.method == 'POST':
        input_text = request.form.get('input_text', '')
        mode = request.form.get('mode', 'encode')

        if mode == 'encode':
            output = encode_message_to_code(input_text)
        elif mode == 'decode':
            output = decode_code_to_message(input_text)

    return render_template('tool.html', output=output, input_text=input_text, mode=mode)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)