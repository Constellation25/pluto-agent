from fastapi import FastAPI
app=FastAPI(title='pluto-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'pluto-agent'}
