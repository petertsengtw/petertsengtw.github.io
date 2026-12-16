---
title: "用 MCP 自動產製衛教影片"
description: "今晚做了一件讓自己有點興奮、又有點挫折的事。 嘗試用 #MCP（Model Context Protocol） 把 #Claude、#Hac…"
date: 2026-04-11 01:51:16 +0800
categories: ai
tags: [fb, mcp]
header:
  og_image: /assets/images/fb/43-0.jpg
  teaser: /assets/images/fb/43-0.jpg
toc: false
---

![用 MCP 自動產製衛教影片](/assets/images/fb/43-0.jpg)

*（原貼文附影片，尚未上傳）*

今晚做了一件讓自己有點興奮、又有點挫折的事。

嘗試用 #MCP（Model Context Protocol） 把 #Claude、#HackMD、#Replicate 串在一起，讓 AI 自動完成一整條「衛教影片產製流程」——從撰寫內容、存成筆記，到生成宣導影片，全程不用我手動操作剪輯軟體。

主題選的是 #口腔癌防治。

流程是這樣的：

叫 Claude 寫一份口腔癌防治衛教手冊（三要 + 五字訣）  
透過 MCP 自動存進 HackMD，取得筆記連結  
再呼叫 Replicate 的影片模型，生成 9 秒 16:9 宣導影片  
技術上，全部跑通了。

但現實是——

途中踩了三個坑：帳號 #餘額不夠、參數填錯、請求逾時。  
最後影片生出來，畫面是一個美國男子躺在診療床上張著嘴，一支手電筒照他嘴巴。😅

跟想像中的衛教影片，差了十萬八千里。  
而且 9 秒要價快一塊美金，多拍幾段就燒光了。

「跑通」跟「做出真正有用的東西」，中間還有很長一段路。

Prompt 怎麼寫、模型怎麼選、成本怎麼控制、輸出品質怎麼把關⋯⋯每一關都是學問。

MCP 讓 AI 從聊天工具變成「真的可以做事的代理人」，這個方向我覺得對。  
只是今晚，我才剛推開門縫而已。

離終點，還很遠。  
但至少，今天踏出去了。

📓 完整筆記在這： <https://hackmd.io/@petertseng/HJ-kP283bx>  
想實際操作的人可參考一下，也可分享想法給我...大家一起學習

\#MCP #ClaudeAI #HackMD #Replicate #AI自動化 #口腔癌防治 #每天學一點 #踩坑日記
