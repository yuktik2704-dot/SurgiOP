const express = require('express');
const cors = require('cors');
const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

// 1. Health Check (To see if the server is alive)
app.get('/api/health', (req, res) => {
    res.json({ 
        status: "Success", 
        message: "SurgiOP Backend is officially online!",
        timestamp: new Date()
    });
});

// 2. Triage Route (Where the patient data goes)
app.post('/api/triage', (req, res) => {
    // This is where we will eventually call your Python AI Brain
    console.log("Data received:", req.body);
    res.json({ message: "Triage data received by backend!" });
});

app.listen(PORT, () => {
    console.log(`🚀 SurgiOP Server is running on http://localhost:${PORT}`);
});