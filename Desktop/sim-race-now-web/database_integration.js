// database_integration.js - GT7 Setup Manager Database Integration
const DATABASE_URL = "postgresql://neondb_owner:npg_9vQ6yelgiJqC@ep-soft-cherry-a5jog3xh-pooler.us-east-2.aws.neon.tech/neondb?sslmode=require";

// Funzione per query database
async function queryDatabase(query, params = []) {
    const { Pool } = require('pg');
    const pool = new Pool({
        connectionString: DATABASE_URL,
        ssl: { rejectUnauthorized: false }
    });
    
    try {
        const result = await pool.query(query, params);
        return result.rows;
    } catch (error) {
        console.error('Database error:', error);
        return [];
    } finally {
        await pool.end();
    }
}

// Ottieni leaderboard
async function getLeaderboard(limit = 10) {
    const query = `
        SELECT u.username, u.display_name, u.skulls_balance,
               COALESCE(l.total_points, 0) as total_points, 
               COALESCE(l.wins, 0) as wins, 
               COALESCE(l.podiums, 0) as podiums, 
               COALESCE(l.title, 'Rookie') as title
        FROM users u
        LEFT JOIN leaderboard l ON u.id = l.user_id
        ORDER BY COALESCE(l.total_points, 0) DESC
        LIMIT $1
    `;
    return await queryDatabase(query, [limit]);
}

// Test connessione
async function testConnection() {
    try {
        const result = await queryDatabase('SELECT NOW() as time');
        const countResult = await queryDatabase('SELECT COUNT(*) as users FROM users');
        console.log('✅ Database connesso:', result[0].time);
        console.log('👥 Utenti nel database:', countResult[0].users);
        return true;
    } catch (error) {
        console.error('❌ Errore database:', error);
        return false;
    }
}

module.exports = { getLeaderboard, testConnection, queryDatabase };
