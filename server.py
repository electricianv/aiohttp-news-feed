import asyncio
import json
from aiohttp import web, WSMsgType

# Этот set будет хранить все активные WebSocket-соединения.
websockets = set()

async def broadcast_news(news_data):
    """
    Рассылает новостное сообщение всем подключенным клиентам.
    """
    # ФИНАЛЬНОЕ ИСПРАВЛЕНИЕ: Добавляем ensure_ascii=False для корректной отправки кириллицы.
    message_json = json.dumps(news_data, ensure_ascii=False)
    
    for ws in set(websockets):
        try:
            await ws.send_str(message_json)
        except ConnectionResetError:
            print("Client connection reset, could not send message.")
        except Exception as e:
            print(f"An error occurred while sending a message: {e}")


async def websocket_handler(request):
    """
    Обработчик для WebSocket-соединений.
    """
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    websockets.add(ws)
    print('Client connected. Total clients:', len(websockets))

    try:
        async for msg in ws:
            if msg.type == WSMsgType.TEXT:
                if msg.data == 'ping':
                    await ws.send_str('pong')
                else:
                    print(f"Received message from client: {msg.data}")
            elif msg.type == WSMsgType.ERROR:
                print(f'WebSocket connection closed with exception {ws.exception()}')
    finally:
        websockets.remove(ws)
        print('Client disconnected. Total clients:', len(websockets))

    return ws


async def post_news_handler(request):
    """
    Обработчик для POST-запросов на /news.
    """
    try:
        data = await request.json()
        
        if 'message' not in data:
            return web.Response(text='{"error": "message field is required"}', status=400, content_type='application/json')
            
        print(f"Received new news: {data['message']}")
        
        await broadcast_news(data)
        
        return web.Response(text='{"status": "ok"}', status=200, content_type='application/json')
    except json.JSONDecodeError:
        return web.Response(text='{"error": "Invalid JSON"}', status=400, content_type='application/json')
    except Exception as e:
        return web.Response(text=f'{{"error": "{str(e)}"}}', status=500, content_type='application/json')

async def index_handler(request):
    """
    Обработчик, который отдает нашу HTML-страницу.
    """
    return web.FileResponse('./index.html')

app = web.Application()

app.add_routes([
    web.get('/', index_handler),
    web.get('/ws', websocket_handler),
    web.post('/news', post_news_handler)
])

if __name__ == '__main__':
    web.run_app(app, host='localhost', port=8080)
    print("Server started on http://localhost:8080")
