import mongoose from "mongoose";

const draftSchema = new mongoose.Schema({
  platform: { type: String, enum: ["reddit","quora"], required: true },
  type: { type: String, enum:["post","comment"], required:true },

  content: { type: String, required:true },
  variations: [{ type:String }],  // AI rewrite variations

  sourcePostId: { type:String }, // where comment will be posted
  keywords: [{ type:String }], 

  status: { type:String, enum:["pending","approved","posted"], default:"pending" },

  createdAt: { type:Date, default:Date.now },
  postedAt: { type:Date },
});

export default mongoose.model("Draft", draftSchema);
