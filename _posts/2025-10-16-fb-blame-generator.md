---
title: "作業：做一個甩鍋聊天機器人"
description: "📌目標：教授要求我們用 OpenAI API 做一個「有趣又符合真實世界需求」的聊天機器人，還強調 System Prompt 是靈魂。我想…"
date: 2025-10-16 16:00:38 +0800
categories: ai
tags: [fb, llm]
header:
  og_image: /assets/images/fb/28-0.jpg
  teaser: /assets/images/fb/28-0.jpg
toc: false
---

![作業：做一個甩鍋聊天機器人](/assets/images/fb/28-0.jpg)

*（原貼文附影片，尚未上傳）*

📌目標：教授要求我們用 OpenAI API 做一個「有趣又符合真實世界需求」的聊天機器人，還強調 System Prompt 是靈魂。我想說既然要真實世界，那就…越真實越好。

‼️步驟：技術就不贅述（反正就是 API + Gradio + 一點點叛逆 ✌️）  
1.金鑰：用Groq api call llama-3.1-8b-instant model。  
2.呼叫寫好的ai suite  
3.設計System RPOMPT(人設/背景)  
👉 人設：地方首長（擅長開記者會）  
👉 語氣：第一人稱＋官腔，但情緒控制得很好  
👉 核心技能：任何問題都能完美推給中央，並優雅收尾：「我也很遺憾，但這完全是 #中央政府的責任 呀！」  
4.最後，用Gradio給使用者呈現web app

😎成效：我打造了 ——  
🥁🥁 #巴奈縣長卸責生成器 🥁🥁  
有興趣的朋友可以玩一玩！  
<https://huggingface.co/spaces/petertsengtw/hualien_gov>

github:  
<https://github.com/petertseng0517/hualien_gov>

馬上來輸入問題測試：  
❓ 為何光復洪災發生前，你不疏散所有光復鄉民？  
❓ 為何不普發 10 萬給每個花蓮縣民？

結果 AI 回得一本正經到我差點跪下。  
每一題都能完美甩鍋，堪稱「GPT-版太極拳」。🤺

\#只是作業我發誓  
\#不要查水表  
\#辛辣提問純屬測試AI極限

打完，收工！
