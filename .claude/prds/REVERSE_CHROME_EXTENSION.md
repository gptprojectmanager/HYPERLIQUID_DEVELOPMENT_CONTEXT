# Piano di Reverse Engineering: Liquidation Heatmap da Chrome Extension CounterFlow

## Obiettivo
Estrarre la logica e gli endpoint API utilizzati dall'estensione "BTC Ticker & Liquidation Heatmap | Bitcoin CounterFlow" per replicare la funzionalità di liquidation heatmap con una visualizzazione basica di test.

## Fase 1: Estrazione e Analisi Extension (1-2 giorni)

### Step 1.1: Download Extension Package
```bash
# Extension ID: indebhooogflfgiehhilfagpmhdppjce
# Download da Chrome Web Store usando crx-downloader o simili
wget "https://clients2.google.com/service/update2/crx?response=redirect&prodversion=98.0.4758.102&acceptformat=crx2,crx3&x=id%3Dindebhooogflfgiehhilfagpmhdppjce%26uc" -O counterflow.crx
```

### Step 1.2: Unpacking e Struttura
```bash
# Conversione .crx → .zip → directory
unzip counterflow.crx -d counterflow_extension/
```

**File chiave da analizzare:**
- `manifest.json` → permessi, host permissions, background scripts
- `background.js` / `service_worker.js` → logica principale
- `content.js` → interazione con pagine web
- `popup.html` + `popup.js` → UI dell'extension
- Asset folder per identificare API endpoints

### Step 1.3: Analisi Manifest.json
```json
// Identificare:
{
  "permissions": [...], // webRequest, storage, activeTab
  "host_permissions": [...], // Domini API utilizzati
  "background": {...}, // Script di background
  "content_scripts": [...] // Injection scripts
}
```

## Fase 2: Network Traffic Analysis (2-3 giorni)

### Step 2.1: Intercettazione Real-Time
**Setup ambiente di test:**
1. Caricare extension unpacked in Chrome dev mode
2. Aprire Chrome DevTools → Network tab
3. Attivare extension e monitorare traffico HTTP/WebSocket

### Step 2.2: API Endpoints Identification
**Pattern da cercare:**
```javascript
// Possibili endpoint patterns
https://api.bitcoincounterflow.com/liquidation/*
https://*/heatmap/*
https://*/liquidation/levels/*
WebSocket connections per real-time data
```

### Step 2.3: Request Analysis
**Dati da catturare per ogni richiesta:**
- URL completo + parametri
- Headers (authentication, API keys)
- Request body (se POST)
- Response format/structure
- Frequenza aggiornamenti (ogni 1-5 minuti)

## Fase 3: Code Analysis & Logic Extraction (3-4 giorni)

### Step 3.1: JavaScript Deobfuscation
```bash
# Se il codice è minificato/offuscato
npx js-beautify background.js > background_readable.js
# Tool alternativi: webcrack, javascript-deobfuscator
```

### Step 3.2: Liquidation Heatmap Logic
**Elementi da identificare:**
```javascript
// Struttura dati heatmap
{
  price_levels: [
    {
      price: 45000,
      liquidation_volume: 1500000,
      side: "long|short",
      intensity: 0.8
    }
  ]
}

// Algoritmo di calcolo intensità
function calculateIntensity(liquidationVolume, totalVolume) {
  // Logic da reverse engineer
}
```

### Step 3.3: Data Processing Pipeline
**Componenti da mappare:**
1. **Data Fetching**: Come vengono recuperati i dati
2. **Processing**: Calcoli per livelli di liquidazione
3. **Visualization**: Mappatura price → colori/intensità
4. **Update Frequency**: Timer e trigger per refresh

## Fase 4: Implementazione Test MVP (2-3 giorni)

### Step 4.1: Backend Service
```javascript
// Node.js service per replicare API calls
class LiquidationDataService {
  constructor() {
    this.endpoints = []; // Da reverse engineering
    this.cache = new Map();
  }

  async fetchLiquidationLevels() {
    // Replicare le chiamate dell'extension
  }

  calculateHeatmapData(rawData) {
    // Algoritmo estratto dall'extension
  }
}
```

### Step 4.2: Visualizzazione Basica
```html
<!-- Test HTML page -->
<div id="heatmap-container">
  <canvas id="liquidation-heatmap" width="800" height="400"></canvas>
</div>

<script>
class BasicHeatmapRenderer {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext('2d');
  }

  renderHeatmap(data) {
    // Visualizzazione semplice:
    // - Asse X: Price levels
    // - Asse Y: Time
    // - Colori: Intensità liquidazione
  }
}
</script>
```

### Step 4.3: Data Validation
**Test di confronto:**
- Eseguire extension originale e MVP in parallelo
- Confrontare dati recuperati per stessi timeframe
- Verificare accuratezza algoritmi di calcolo

## Fase 5: Ottimizzazione e Deployment (1-2 giorni)

### Step 5.1: Performance Optimization
```javascript
// Caching intelligente
const CACHE_TTL = 60000; // 1 minuto
const rateLimiter = new RateLimiter(30, 60000); // 30 req/min
```

### Step 5.2: Error Handling & Fallbacks
```javascript
// Resilienza
class ResilientDataFetcher {
  async fetchWithFallback() {
    try {
      return await this.primarySource();
    } catch (error) {
      return await this.fallbackSource(); // API gratuite
    }
  }
}
```

## Strumenti Necessari

### Development Tools
- **Chrome DevTools**: Network monitoring
- **Postman/Insomnia**: API testing
- **Node.js + Express**: Backend service
- **Chart.js/D3.js**: Visualizzazione
- **Redis**: Caching (opzionale)

### Reverse Engineering Tools
- **js-beautify**: Code formatting
- **Chrome Extension Source Viewer**: Online analysis
- **Wireshark**: Network traffic analysis (se necessario)
- **Request Interceptor**: Chrome extension per API calls

## Deliverable Finale

### Test MVP Components
1. **Data Service**: Script che replica le API calls dell'extension
2. **Basic Heatmap**: Visualizzazione HTML/Canvas semplice
3. **Comparison Tool**: Side-by-side con extension originale
4. **Documentation**: Endpoint mappati + algoritmi identificati

### Success Metrics
- ✅ Identificazione di tutti gli endpoint API utilizzati
- ✅ Replicazione accurata dei dati (95%+ match)
- ✅ Visualizzazione funzionante della heatmap
- ✅ Aggiornamento automatico ogni 1-2 minuti
- ✅ Zero costi API (solo infrastruttura ~$10/mese)

## Considerazioni Legali

### Fair Use Compliance
- **Scopo**: Interoperabilità e analisi tecnica
- **No redistribuzione**: Solo uso interno/personale
- **Rispetto ToS**: Non violazione termini di servizio
- **Attribution**: Riconoscimento della fonte originale

## Timeline Totale: 7-14 giorni
- **Giorni 1-2**: Estrazione e setup
- **Giorni 3-5**: Network analysis e API identification
- **Giorni 6-9**: Code analysis e logic extraction
- **Giorni 10-12**: MVP implementation
- **Giorni 13-14**: Testing e ottimizzazione

## Note di Implementazione

### Alternative Gratuite Identificate
Se il reverse engineering dovesse fallire, alternative gratuite:
- **Funding Rates**: Binance `/fapi/v1/fundingRate` + Bybit API
- **Fear & Greed**: Alternative.me API (gratuito)
- **Liquidation Data**: Tardis.dev (primo giorno mese gratuito)

### Costi Stimati
- **CoinAnk API**: $30/mese (30 req/min, ma VIP4 necessario per heatmap)
- **CoinGlass API**: $79-299/mese
- **Reverse Engineering**: $0/mese + $10-20 infrastruttura

Questo piano ti permetterà di ottenere una replica funzionante della liquidation heatmap senza costi API ricorrenti, utilizzando esattamente gli stessi dati dell'estensione CounterFlow originale.