import express from "express";
import mongoose from "mongoose";
import dotenv from "dotenv";
import cors from "cors";

import Draft from "./models/Draft.js";
import { postToReddit, postToQuora } from "./services/poster.js";

dotenv.config();

mongoose.connect(process.env.MONGO_URL);

const app = express();
app.use(cors());
app.use(express.json());

app.get("/", (req,res)=> res.send("Elitewash Backend Running 🚀"));

app.get("/drafts/pending", async(req,res)=>{
    const data = await Draft.find({status:"pending"});
    res.json(data);
});

app.put("/drafts/update/:id", async(req,res)=>{
    const draft = await Draft.findByIdAndUpdate(
        req.params.id,
        {content:req.body.content},
        {new:true}
    );
    res.json(draft);
});

app.post("/drafts/approve/:id", async(req,res)=>{
    const draft = await Draft.findById(req.params.id);

    if(!draft) return res.status(404).send("Draft not found");

    // platform based posting
    if(draft.platform==="reddit") await postToReddit(draft);
    if(draft.platform==="quora")  await postToQuora(draft);

    draft.status="posted"; 
    draft.postedAt=new Date();
    await draft.save();

    res.json({success:true,message:"Posted Successfully"});
});

app.post("/scan/all", async(req,res)=>{
    try {
        // Trigger Python agent to scan all platforms
        const { spawn } = await import('child_process');
        const pythonProcess = spawn('python3', ['../python-agent/multi_scanner.py'], {
            cwd: process.cwd() + '/apps/backend-node'
        });
        
        pythonProcess.on('close', (code) => {
            console.log(`Multi-platform scanner finished with code ${code}`);
        });
        
        res.json({success:true,message:"Multi-platform scan initiated"});
    } catch (error) {
        console.error('Scan error:', error);
        res.status(500).json({error:"Scan failed"});
    }
});

const PORT = process.env.PORT || 3001;
app.listen(PORT, '0.0.0.0', () => console.log(`Server running on http://localhost:${PORT}`));