const express = require('express');
const mysql = require('mysql2');
const cors = require('cors');
const bcrypt = require('bcryptjs');

const app = express();
const PORT = 3000;

// --- MIDDLEWARE ---
app.use(cors()); // Allow requests from your frontend
app.use(express.json()); // Allow server to accept JSON data

// --- DATABASE CONNECTION ---
const db = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: 'teja',
    database: 'covid_db',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
}).promise();


// --- API ROUTES ---

// Route for User Registration
app.post('/register', async (req, res) => {
    const { username, email, password } = req.body;

    // Basic validation
    if (!username || !email || !password) {
        return res.status(400).json({ message: 'Please provide all required fields.' });
    }

    try {
        // Check if user already exists
        const [users] = await db.query('SELECT * FROM users WHERE username = ? OR email = ?', [username, email]);
        if (users.length > 0) {
            return res.status(409).json({ message: 'Username or email already exists.' });
        }

        // Hash the password before storing it
        const salt = await bcrypt.genSalt(10);
        const hashedPassword = await bcrypt.hash(password, salt);

        // Insert new user into the database
        await db.query('INSERT INTO users (username, email, password) VALUES (?, ?, ?)', [username, email, hashedPassword]);

        res.status(201).json({ message: 'User registered successfully!' });

    } catch (error) {
        console.error('Registration Error:', error);
        res.status(500).json({ message: 'Server error during registration.' });
    }
});

// Route to get all comments
app.get('/comments', async (req, res) => {
    try {
        const [comments] = await db.query('SELECT * FROM comments ORDER BY created_at DESC');
        res.status(200).json(comments);
    } catch (error) {
        console.error('Fetch Comments Error:', error);
        res.status(500).json({ message: 'Could not fetch comments.' });
    }
});

// Route to post a new comment
app.post('/comments', async (req, res) => {
    const { username, comment_text } = req.body;

    if (!username || !comment_text) {
        return res.status(400).json({ message: 'Username and comment text are required.' });
    }

    try {
        // Note: In a real app, you'd get user_id from a logged-in session.
        // For simplicity, we are just using the provided username.
        await db.query('INSERT INTO comments (username, comment_text) VALUES (?, ?)', [username, comment_text]);
        res.status(201).json({ message: 'Comment posted successfully!' });
    } catch (error) {
        console.error('Post Comment Error:', error);
        res.status(500).json({ message: 'Server error while posting comment.' });
    }
});

// --- START THE SERVER ---
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});