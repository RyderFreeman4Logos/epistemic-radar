# Summary

本文指出RAG的难点不仅在于找到正确的文本块，更在于扁平索引导致块间层级与上下文关联丢失。LandingAI推出的ADE Section功能通过解析文档构建实际层级结构，将块的位置信息附加至嵌入前，有效解决多章节上下文缺失问题。该方案支持按章节或子块灵活检索，提升搜索范围控制与引用准确性。建议工作流为先运行ADE Parse，再运行ADE Section。

Source: https://x.com/landingai/status/2070525408152625615?s=12


---

# @LandingAI
**LandingAI**

The hard part of RAG isn't finding the right chunk!

When you chunk a document for RAG, each chunk lands in the index on its own, disconnected from the section it came from. So two chunks with identical text, but from completely different parts of the document, look exactly the same to a flat index.

That becomes a problem the moment a question needs context from more than one section. The chunks come back, but how they relate to each other gets lost.

ADE Section fixes this. It reads the parsed document, builds the actual hierarchy, and figures out where every chunk falls within it. That gets attached to the chunk before it's embedded.

Once that's in place, a broad question can stay at the section level. A specific one can drop into a sub-chunk. You can scope a search to one part of a document instead of the whole thing.

Citations get more accurate too. The model knows exactly which section a fact came from.

Run ADE Parse, then run ADE Section.

![image](https://pbs.twimg.com/media/HLv71embwAApfKE.jpg?name=orig)
