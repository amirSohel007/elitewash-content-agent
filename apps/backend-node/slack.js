import { App } from "@slack/bolt";
import Draft from "./models/Draft.js";

export const slack = new App({
    token: process.env.SLACK_TOKEN,
    signingSecret: process.env.SLACK_SECRET
});

// list pending drafts
slack.command("/elitewash", async({ack,say})=>{
    await ack();
    const drafts = await Draft.find({status:"pending"}).limit(5);
    drafts.forEach(d=>{
        say(`*Draft:* ${d.content.slice(0,200)}... \nApprove: /approve_${d._id}`);
    });
});

// approve via /approve_id
slack.message(/approve_(.*)/, async({context,say})=>{
    const id = context.matches[1];
    const draft = await Draft.findById(id);

    say(`Approved. Posting now...`);
});
