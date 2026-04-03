const express = require('express');
const cors = require('cors');
const { v4: uuidv4 } = require('./node_modules1/uuid/dist/esm-browser');
const axios = require('./node_modules1/axios/index.d.cts'); 
const app = express();

app.use(cors());
app.use(express.json());

// --- MOCK DATABASE ---
const surgeons = [
    { id: 1, name: "Dr. Rajesh Kumar", specialty: "Cardiovascular", lat: 28.6139, lng: 77.2090, available: true },
    { id: 2, name: "Dr. Meena Devi", specialty: "Neurosurgeon", lat: 28.5355, lng: 77.3910, available: true },
    { id: 3, name: "Dr. Amit Shah", specialty: "Orthopedic", lat: 28.7041, lng: 77.1025, available: false }
];

// Basic Health Check
app.get('/api/health', (req, res) => {
    res.json({ status: "SurgiOp Backend is Online!" });
});

// Helper Function: Calculate distance between two coordinates (in km)
const calculateDistance = (lat1, lon1, lat2, lon2) => {
    const R = 6371; 
    const dLat = (lat2 - lat1) * Math.PI / 180;
    const dLon = (lon2 - lon1) * Math.PI / 180;
    const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
              Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * Math.sin(dLon/2) * Math.sin(dLon/2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
    return R * c; 
};


// --- LAYER 1: AI-POWERED TRIAGE ---
app.post('/api/triage', async (req, res) => {
    try {
        if (!req.body || Object.keys(req.body).length === 0) {
            return res.status(400).json({ error: "Patient data required" });
        }   
        const patientData = req.body;
        
        // Prepare payload for Python AI (Flask app on port 5000)
        const aiPayload = {
            age: patientData.age || 30,
            systolic_bp: patientData.systolic_bp || 120,
            heart_rate: patientData.heart_rate || 80,
            oxygen_saturation: patientData.oxygen_saturation || 95,
            temperature: patientData.temperature || 37,
            pain_severity: patientData.pain_severity || 5,
            bleeding_present: patientData.bleeding_present || 0,
            hours_since_onset: patientData.hours_since_onset || 2
        };
        console.log("AI Payload:", aiPayload);
        const aiResponse = await axios.post('http://127.0.0.1:5000/predict', aiPayload);
        const urgency_level = aiResponse.data.urgency_level;
        const confidence = aiResponse.data.confidence;

        res.json({ 
            triageId: uuidv4(), 
            urgency_level: urgency_level, 
            confidence: confidence || 0.9, 
            message: `Patient classified as ${urgency_level} urgency. Immediate action recommended`,
            source: "Random Forest ML Model"
        });
        console.log(`[AI SUCCESS] Predicted Urgency: ${urgency_level}`);
    } catch (error) {
        console.error("AI Error:", error.message);
        res.status(500).json({ error: "AI Model offline. Ensure python app.py is running on port 5000." });
    }
});

// --- LAYER 1.5: SURGEON MATCHING ---
app.post('/api/surgeon-match', (req, res) => {
    const { patientLocation, urgencyLevel } = req.body;
    
    const availableSurgeons = surgeons.filter(s => s.available);

    const nearbySurgeons = availableSurgeons
    .map(surgeon => {
        const distance = calculateDistance(
            patientLocation.latitude,
            patientLocation.longitude,
            surgeon.lat,
            surgeon.lng
        );
        return { ...surgeon, distance: distance.toFixed(2) };
    })
    .filter(s => {
        if (urgencyLevel === 'Red') return s.distance <= 50;
        if (urgencyLevel === 'Yellow') return s.distance <= 100;
        return true;
    })
    .sort((a, b) => a.distance - b.distance);

    res.json({
        success: true,
        urgency: urgencyLevel,
        matches: nearbySurgeons
    });
});

// --- LAYER 2: VIDEO CONSULTATION ---
app.post('/api/consult/initiate', (req, res) => {
    const { triageId, surgeonId } = req.body;
    const consultId = uuidv4();
    const sessionId = uuidv4();
    const agoraToken = 'mock_agora_token_' + sessionId.substring(0, 8);

    res.json({
        consultId,
        sessionId,
        agoraToken,
        status: 'session_created',
        message: 'Waiting for specialist to join video call...'
    });
});

// --- LAYER 4: POST-OP MONITORING ---
app.post('/api/monitoring/vitals', (req, res) => {
    const { patientId, vitals } = req.body;
    let complicationRisk = 0.2; 

    if ((vitals.heartRate || 0) > 120) complicationRisk += 0.3;
    if ((vitals.systolicBp || 0)< 90) complicationRisk += 0.3;
    if ((vitals.o2Saturation || 100 )< 92) complicationRisk += 0.2;

    const riskLevel = complicationRisk > 0.7 ? 'HIGH' :
                    complicationRisk > 0.4 ? 'MODERATE' : 'LOW';
    res.json({
        patientId,
        riskLevel,
        complicationRisk: complicationRisk.toFixed(2),
        alert: riskLevel === 'HIGH' ? '⚠️ EMERGENCY ALERT GENERATED' : 'Normal'
    });
});

// --- COST ESTIMATION ---
app.post('/api/cost-estimate', (req, res) => {
    const { procedure, hospitalType } = req.body;
    const baseCosts = { 'appendectomy': 50000, 'trauma_laparotomy': 150000 };
    const multipliers = { 'government': 0.8, 'private': 2.5 };

    const cost = (baseCosts[procedure] || 50000) * (multipliers[hospitalType] || 1);

    res.json({
        procedure,
        estimatedCost: cost,
        affordableAlternatives: hospitalType === 'private' ? [
            { type: 'government', estimatedCost: baseCosts[procedure] * 0.8, message: "Save up to 60% at Govt facilities" }
        ] : []
    });
});

// --- START SERVER ---
app.listen(3000, () => {
    console.log("🚀 SurgiOp Backend running on http://localhost:3000");
});