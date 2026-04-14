from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

app = FastAPI(title="Gestion des Employés API", version="1.0")

# Konfigirasyon CORS - Sa pèmèt frontend la konekte
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",     # Next.js dev server
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://localhost:3002",
    ],
    allow_credentials=True,
    allow_methods=["*"],              # Pèmèt tout method (GET, POST, PUT, DELETE)
    allow_headers=["*"],              # Pèmèt tout headers
)

# Importer les routes
from app.api.v1.employee_routes import employee_routes
from app.db.dependencies import init_db

# Initialiser la base de données
init_db()

# Inclure les routes
app.include_router(employee_routes)

# Interface HTML simple
@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Gestion des Employés - API REST</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 40px;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                animation: fadeIn 0.5s ease-in;
            }
            
            @keyframes fadeIn {
                from {
                    opacity: 0;
                    transform: translateY(-20px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            
            h1 {
                color: #1a1a2e;
                text-align: center;
                margin-bottom: 20px;
                font-size: 2.5em;
            }
            
            h3 {
                color: #1a1a2e;
                margin-bottom: 15px;
                font-size: 1.3em;
            }
            
            .info {
                margin: 30px 0;
                padding: 20px;
                background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
                border-left: 4px solid #667eea;
                border-radius: 10px;
            }
            
            .endpoints {
                background-color: #f8f9fa;
                padding: 20px;
                border-radius: 10px;
                margin: 30px 0;
            }
            
            .endpoint {
                margin: 15px 0;
                padding: 15px;
                background-color: white;
                border-radius: 10px;
                border-left: 4px solid #007bff;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            
            .endpoint:hover {
                transform: translateX(5px);
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }
            
            .method {
                font-weight: bold;
                display: inline-block;
                width: 80px;
                padding: 5px 10px;
                border-radius: 5px;
                text-align: center;
                margin-right: 15px;
            }
            
            .method-get {
                background-color: #28a745;
                color: white;
            }
            
            .method-post {
                background-color: #ffc107;
                color: #333;
            }
            
            .method-put {
                background-color: #fd7e14;
                color: white;
            }
            
            .method-delete {
                background-color: #dc3545;
                color: white;
            }
            
            .url {
                color: #667eea;
                font-family: 'Courier New', monospace;
                font-size: 14px;
            }
            
            .swagger-btn {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 12px 28px;
                text-decoration: none;
                border-radius: 50px;
                display: inline-block;
                margin-top: 20px;
                margin-right: 15px;
                transition: transform 0.2s, box-shadow 0.2s;
                font-weight: 500;
            }
            
            .swagger-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            }
            
            pre {
                background-color: #1e1e2e;
                color: #c9d1d9;
                padding: 20px;
                border-radius: 10px;
                overflow-x: auto;
                font-family: 'Courier New', monospace;
                font-size: 14px;
                margin-top: 15px;
            }
            
            .badge {
                display: inline-block;
                padding: 4px 12px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: 600;
                margin-left: 10px;
            }
            
            .badge-cors {
                background-color: #10b981;
                color: white;
            }
            
            .footer {
                text-align: center;
                margin-top: 40px;
                padding-top: 20px;
                border-top: 1px solid #e9ecef;
                color: #6c757d;
                font-size: 14px;
            }
            
            .team-names {
                display: flex;
                justify-content: center;
                gap: 20px;
                flex-wrap: wrap;
                margin-top: 15px;
            }
            
            .team-name {
                background-color: #f0f2f5;
                padding: 5px 15px;
                border-radius: 20px;
                font-size: 14px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🏢 Gestion des Employés - API REST</h1>
            
            <div class="info">
                <h3>📌 Informations</h3>
                <p>Cette API permet de gérer les employés d'une entreprise avec les opérations CRUD complètes.</p>
                <p><strong>Équipe SCOTT TEAM:</strong></p>
                <div class="team-names">
                    <span class="team-name">AGENORD Freindly</span>
                    <span class="team-name">AUGUSTIN Lovecken</span>
                    <span class="team-name">HERARD Frandy</span>
                    <span class="team-name">PIERRE Reginal Alex</span>
                </div>
                <p style="margin-top: 15px;">
                    <span class="badge badge-cors">✓ CORS Configured</span>
                    <span class="badge" style="background-color: #667eea; color: white;">✓ FastAPI</span>
                    <span class="badge" style="background-color: #3b82f6; color: white;">✓ SQLite</span>
                </p>
            </div>
            
            <div class="endpoints">
                <h3>📡 Endpoints disponibles:</h3>
                
                <div class="endpoint">
                    <span class="method method-get">GET</span>
                    <span class="url">/api/v1/employees/</span>
                    <span style="margin-left: 15px;">- Lister tous les employés</span>
                </div>
                
                <div class="endpoint">
                    <span class="method method-get">GET</span>
                    <span class="url">/api/v1/employees/{id}</span>
                    <span style="margin-left: 15px;">- Obtenir un employé par son ID</span>
                </div>
                
                <div class="endpoint">
                    <span class="method method-post">POST</span>
                    <span class="url">/api/v1/employees/</span>
                    <span style="margin-left: 15px;">- Créer un nouvel employé</span>
                </div>
                
                <div class="endpoint">
                    <span class="method method-put">PUT</span>
                    <span class="url">/api/v1/employees/{id}</span>
                    <span style="margin-left: 15px;">- Modifier un employé</span>
                </div>
                
                <div class="endpoint">
                    <span class="method method-delete">DELETE</span>
                    <span class="url">/api/v1/employees/{id}</span>
                    <span style="margin-left: 15px;">- Supprimer un employé</span>
                </div>
            </div>
            
            <div style="text-align: center;">
                <h3>📖 Documentation interactive:</h3>
                <a href="/docs" target="_blank" class="swagger-btn">📚 Swagger UI</a>
                <a href="/redoc" target="_blank" class="swagger-btn" style="background: linear-gradient(135deg, #17a2b8 0%, #138496 100%);">📖 ReDoc</a>
            </div>
          
            <div class="footer">
                <p>© 2024 SCOTT TEAM - Tous droits réservés</p>
                <p style="font-size: 12px; margin-top: 8px;">API FastAPI avec SQLite | CORS configuré pour Next.js (localhost:3000)</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)