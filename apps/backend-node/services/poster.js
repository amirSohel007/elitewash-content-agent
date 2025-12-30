import snoowrap from "snoowrap";
import axios from "axios";

// rotate multiple accounts from .env
const redditAccounts = process.env.REDDIT_ACCOUNTS ? JSON.parse(process.env.REDDIT_ACCOUNTS) : [];

async function getRedditClient(){
    if(redditAccounts.length === 0) {
        throw new Error("No Reddit accounts configured");
    }
    const acc = redditAccounts[Math.floor(Math.random()*redditAccounts.length)];
    return new snoowrap({
        userAgent: "elitewash-agent",
        clientId: acc.clientId,
        clientSecret: acc.clientSecret,
        username: acc.username,
        password: acc.password
    });
}

export async function postToReddit(draft){
    const reddit = await getRedditClient();

    if(draft.type==="post"){
        await reddit.getSubreddit("Sneakers").submitSelfpost({
            title:"Shoe Cleaning Help + Experience",
            text:draft.content
        });
    }

    if(draft.type==="comment"){
        const post = reddit.getSubmission(draft.sourcePostId);
        await post.reply(draft.content);
    }

    console.log("Reddit posted ✔");
}

export async function postToQuora(draft){
    // Quora automation will be added using puppeteer/Playwright
    console.log("Quora integration placeholder");
}
