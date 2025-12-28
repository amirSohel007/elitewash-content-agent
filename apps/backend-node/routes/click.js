import express from "express";
import shortid from "shortid";
import Click from "../models/Click.js";

const router = express.Router();

router.get("/go/:id", async(req,res)=>{
    const c = await Click.findOne({short:req.params.id});
    if(!c) return res.status(404).send("Invalid link");
    c.clicks++;
    c.save();
    res.redirect(c.url);
});

export default router;
