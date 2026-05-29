from flask import Flask, request
from datetime import datetime
import pytz

app = Flask(__name__)

@app.route('/')
def current_time():
    # Получаем параметр bg из строки браузера
    # Например: http://localhost/?bg=red
    bg_color = request.args.get('bg')
    
    # Московское время
    moscow_tz = pytz.timezone('Europe/Moscow')
    now = datetime.now(moscow_tz)
    time_str = now.strftime('%Y-%m-%d %H:%M:%S')
    
    # Если цвет не указан, фон будет белым
    if bg_color:
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Текущее время</title>
            <style>
                body {{
                    background-color: {bg_color};
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }}
                .container {{
                    text-align: center;
                    background: rgba(255,255,255,0.8);
                    padding: 30px;
                    border-radius: 15px;
                }}
                h1 {{ color: #333; }}
                .time {{ font-size: 48px; font-weight: bold; color: #0066cc; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Текущее московское время</h1>
                <div class="time">{time_str}</div>
                <p>Для смены фона добавьте параметр ?bg=цвет</p>
                <p>Примеры: ?bg=red, ?bg=lightblue, ?bg=#ffcc00</p>
            </div>
        </body>
        </html>
        """
    else:
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Текущее время</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }}
                .container {{
                    text-align: center;
                    background: rgba(255,255,255,0.9);
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 0 20px rgba(0,0,0,0.1);
                }}
                h1 {{ color: #333; }}
                .time {{ font-size: 48px; font-weight: bold; color: #0066cc; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Текущее московское время</h1>
                <div class="time">{time_str}</div>
                <p>Для смены фона добавьте параметр ?bg=цвет</p>
                <p>Примеры: ?bg=red, ?bg=lightblue, ?bg=#ffcc00</p>
            </div>
        </body>
        </html>
        """
    
    return html

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
