// GT7 Setup Manager con Database Neon - Versione 2.0
const db = require('./database_integration.js');

// Stato globale dell'app
let currentUser = null;
let leaderboardData = [];
let isOnlineMode = false;

// Inizializzazione app
document.addEventListener('DOMContentLoaded', async function() {
    console.log('🚀 GT7 Setup Manager v2.0 - Avvio...');
    
    // Test connessione database
    isOnlineMode = await db.testConnection();
    
    if (isOnlineMode) {
        console.log('✅ Modalità ONLINE - Database connesso');
        await loadDataFromDatabase();
    } else {
        console.log('⚠️ Modalità OFFLINE - Dati statici');
        loadStaticData();
    }
    
    renderApp();
});

// Carica dati dal database
async function loadDataFromDatabase() {
    try {
        leaderboardData = await db.getLeaderboard(10);
        console.log(`📊 Caricati ${leaderboardData.length} giocatori dal database`);
    } catch (error) {
        console.error('❌ Errore caricamento:', error);
        isOnlineMode = false;
        loadStaticData();
    }
}

// Dati statici di fallback
function loadStaticData() {
    leaderboardData = [
        { username: 'Rik', display_name: 'Riccardo', total_points: 680, skulls_balance: 125, title: 'Expert' },
        { username: 'SpeedDemon', display_name: 'Marco Veloce', total_points: 450, skulls_balance: 89, title: 'Advanced' },
        { username: 'DriftKing', display_name: 'Luca Drift', total_points: 520, skulls_balance: 156, title: 'Advanced' }
    ];
}

// Render principale dell'app
function renderApp() {
    renderHeader();
    renderLeaderboard();
    renderStats();
    renderSetupLibrary();
    
    // Auto-refresh ogni 30 secondi se online
    if (isOnlineMode) {
        setInterval(async () => {
            if (document.visibilityState === 'visible') {
                await loadDataFromDatabase();
                renderLeaderboard();
                renderStats();
            }
        }, 30000);
    }
}

// Render header con stato connessione
function renderHeader() {
    const headerContainer = document.getElementById('app-header') || document.body;
    const statusIcon = isOnlineMode ? '🟢' : '🔴';
    const statusText = isOnlineMode ? 'DATABASE LIVE' : 'MODALITÀ OFFLINE';
    
    const headerHTML = `
        <div class="app-header">
            <h1>🏎️ GT7 Setup Manager v2.0</h1>
            <div class="connection-status">
                <span class="status-indicator">${statusIcon} ${statusText}</span>
                <div class="last-update">Aggiornato: ${new Date().toLocaleTimeString()}</div>
            </div>
        </div>
    `;
    
    if (document.getElementById('app-header')) {
        document.getElementById('app-header').innerHTML = headerHTML;
    } else {
        headerContainer.insertAdjacentHTML('afterbegin', headerHTML);
    }
}

// Render classifica
function renderLeaderboard() {
    const container = document.getElementById('leaderboard') || 
                     document.getElementById('players-list') ||
                     document.body;
    
    if (!container || !leaderboardData.length) return;
    
    const leaderboardHTML = leaderboardData.map((player, index) => {
        const position = index + 1;
        const medal = position <= 3 ? ['🥇', '🥈', '🥉'][position - 1] : `#${position}`;
        const titleIcon = getTitleIcon(player.title);
        
        return `
            <div class="player-card ${position <= 3 ? 'podium' : ''}" data-position="${position}">
                <div class="player-info">
                    <span class="position">${medal}</span>
                    <div class="player-details">
                        <h3 class="player-name">${player.display_name || player.username}</h3>
                        <div class="player-stats">
                            <span class="title">${titleIcon} ${player.title}</span>
                            <span class="wins">🏆 ${player.wins || 0} vittorie</span>
                            <span class="podiums">🏅 ${player.podiums || 0} podi</span>
                        </div>
                    </div>
                </div>
                <div class="player-score">
                    <div class="points">${player.total_points || 0}</div>
                    <div class="skulls">💀 ${player.skulls_balance || 0}</div>
                </div>
            </div>
        `;
    }).join('');
    
    container.innerHTML = `
        <div class="leaderboard-section">
            <div class="section-header">
                <h2>🏆 Classifica Live ${isOnlineMode ? '(Database)' : '(Offline)'}</h2>
                <div class="player-count">${leaderboardData.length} piloti registrati</div>
            </div>
            <div class="leaderboard-list">
                ${leaderboardHTML}
            </div>
        </div>
    `;
}

// Render statistiche
function renderStats() {
    const container = document.getElementById('stats') || 
                     document.getElementById('app-stats') ||
                     document.body;
    
    if (!container || !leaderboardData.length) return;
    
    const totalPoints = leaderboardData.reduce((sum, p) => sum + (p.total_points || 0), 0);
    const totalSkulls = leaderboardData.reduce((sum, p) => sum + (p.skulls_balance || 0), 0);
    const avgPoints = Math.round(totalPoints / leaderboardData.length);
    const topPlayer = leaderboardData[0];
    
    container.innerHTML = `
        <div class="stats-section">
            <div class="section-header">
                <h2>📊 Statistiche Community</h2>
            </div>
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number">${leaderboardData.length}</div>
                    <div class="stat-label">👥 Piloti Attivi</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">${totalPoints}</div>
                    <div class="stat-label">🏁 Punti Totali</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">${totalSkulls}</div>
                    <div class="stat-label">💀 Skulls in Circolazione</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">${avgPoints}</div>
                    <div class="stat-label">📈 Media Punti</div>
                </div>
            </div>
            <div class="champion-spotlight">
                <h3>👑 Campione Attuale</h3>
                <div class="champion-info">
                    <strong>${topPlayer.display_name || topPlayer.username}</strong> - 
                    ${topPlayer.total_points} punti, ${topPlayer.skulls_balance} skulls
                </div>
            </div>
        </div>
    `;
}

// Render setup library (placeholder)
function renderSetupLibrary() {
    const container = document.getElementById('setup-library') || 
                     document.getElementById('setups') ||
                     document.body;
    
    if (!container) return;
    
    container.innerHTML = `
        <div class="setup-section">
            <div class="section-header">
                <h2>🏎️ Setup Library ${isOnlineMode ? '(Coming Soon)' : '(Offline Mode)'}</h2>
            </div>
            <div class="setup-placeholder">
                <p>📱 Setup condivisi e download disponibili prossimamente!</p>
                <p>🔧 Il database è pronto per gestire setup personalizzati.</p>
                ${isOnlineMode ? '<p>✅ Connessione database attiva - Funzionalità in arrivo!</p>' : '<p>❌ Modalità offline - Connetti il database per funzionalità complete</p>'}
            </div>
        </div>
    `;
}

// Utility functions
function getTitleIcon(title) {
    const icons = {
        'Champion': '👑',
        'Expert': '⭐',
        'Advanced': '🏅', 
        'Intermediate': '📈',
        'Rookie': '🔰'
    };
    return icons[title] || '🏁';
}

// Export per testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { renderApp, loadDataFromDatabase, getTitleIcon };
}

console.log('📝 GT7 Setup Manager v2.0 script caricato');
