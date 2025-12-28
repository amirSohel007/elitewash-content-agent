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

