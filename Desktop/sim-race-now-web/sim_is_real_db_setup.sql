-- GT7 Setup Manager Database Setup
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    display_name VARCHAR(100),
    skulls_balance INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS leaderboard (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_points INTEGER DEFAULT 0,
    wins INTEGER DEFAULT 0,
    podiums INTEGER DEFAULT 0,
    title VARCHAR(50) DEFAULT 'Rookie',
    season VARCHAR(20) DEFAULT 'current'
);

CREATE TABLE IF NOT EXISTS car_setups (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    name VARCHAR(100) NOT NULL,
    car_name VARCHAR(100) NOT NULL,
    track_name VARCHAR(100) NOT NULL,
    setup_data JSONB NOT NULL,
    is_public BOOLEAN DEFAULT false,
    likes_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Dati di test
INSERT INTO users (username, display_name, skulls_balance) VALUES 
    ('Rik', 'Riccardo', 125),
    ('SpeedDemon', 'Marco Veloce', 89),
    ('DriftKing', 'Luca Drift', 156)
ON CONFLICT (username) DO NOTHING;

INSERT INTO leaderboard (user_id, total_points, wins, podiums, title) 
SELECT u.id, 680, 6, 15, 'Expert' FROM users u WHERE u.username = 'Rik'
ON CONFLICT DO NOTHING;

\echo 'Database GT7 Setup Manager creato con successo!'
