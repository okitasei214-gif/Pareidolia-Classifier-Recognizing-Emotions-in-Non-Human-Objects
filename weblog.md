# Weblog
## 30 JULY 2026
Below is my blog documenting the development of my new project. After learning that my last project had not been approved, I was initially very disappointed—but there’s no doubt that the quality of that one was indeed less than satisfactory. I summarized the lessons learned from the failure of the first project:   
First, the project did not truly demonstrate engagement with the learning
objectives of the unit; second, there was a lack of evidence of the process in machine learning—I did not submit evidence of a complete data training process; third, the content of the weblog and README strayed from the topic; and fourth, I uploaded the code in a single batch, failing to document the development process.  
  
After reflecting on the lessons from the first project, I conducted an extensive online search for resources, studied others’ projects to see what I could learn from them, and brainstormed new ideas. I also reviewed our course material again to see if there were any applicable points. I identified 2 directions I could pursue:  
**1. Gesture/posture-controlled audiovisual interaction.** This is similar to an Interactive Machine Learning project. I could use MediaPipe, or run the Week 2 mimic project to train my own pose classifier using interactive machine learning.  
Listed below are two examples of gesture‑recognition models that I have found.  


assets/21939e1f-9cb8-4dc6-a94c-b45e6425dec2.mp4



assets/924b5e63-501e-403c-929f-fab8e0d2db15.mp4




**2. PyTorch-based image sentiment classification and recognition system.** This involves building a custom model to recognise emotions within images, drawing upon the concepts covered in Week 4 and 5— implementing my own image classifier.  
Listed below are my inspiration sources for the emotion‑recognition model.
![5d57256412db728214e3673c7a5b000](assets/ac5015d5-3da7-4f67-858c-e093ed6b7d8d.jpg)
![dd89f01fd68d277f1fa683c5af6a322](assets/ffddd700-27ab-4dd4-9ee5-90f49b3f7c86.jpg)
![55c3c3574ab1450d22afd543e90a00a](assets/51ac8f7b-8c4e-45c1-8367-ae20df7df07d.jpg)

  
## 3 Aug 2026
Today, I’m continuing to gather relevant inspiration to see if it can serve as supplementary material for my previous two ideas.  
I’ve been searching Rednote and X for resources—such as images and other materials—shared by talented creators. I’ve noticed an interesting phenomenon: people tend to attribute human emotions to non-human objects, perceiving them as if they were making human facial expressions. This phenomenon is also known as “face pareidolia.”  
So I think I can incorporate this into my facial recognition system. By training the model on these perceived “expressions” of inanimate objects, I can investigate the imagined emotional states of my own cherished non‑human belongings, such as my favourite figures, merchandise and plush dolls.
<sup>Illustration of face pareidolia</sup>
![af55bdc4f318e6f75955e2e3e27af81](assets/73fc7b5b-c034-4041-8ab7-6d750e4cec9a.jpg)

![9683d5ab21c8f9535301281d7a65b86](assets/3d3128be-35d1-4423-9e9e-a5a299881767.jpg)

## 5 Aug 2026
### Concept Development—Establishing an Emotional Classification System
I have mimicked non-human emotions as human emotions, dividing them into four major categories: happy, mad, sad, and fear. This is derived from the Chinese four-character idiom “Joy, Anger, Sorrow, and Fear” (xǐ nù āi jù). It broadly encompasses the various emotions experienced by humans. This classification is derived from the basic categories in the traditional Chinese “Theory of the Seven Emotions.”
These four emotions correspond to different psychological mechanisms: joy represents the pleasurable experience of having a need met, while anger stems from the accumulation of tension caused by thwarted desires. These four emotions are commonly found across the mammalian kingdom.
<img width="1520" height="556" alt="51a384167ec2b2e0d9924c79651c9ec" src="assets/5c8d42b1-2c62-4671-a7de-6d65ae7f1967.png" />  
I’ve also collected examples of “face pareidolia” corresponding to each of these four emotions on Pinterest.  
<img width="2021" height="1134" alt="image" src="assets/fc4bb9ff-e66d-4214-933e-97d3e39e4ff5.png" />
<img width="2021" height="945" alt="image" src="assets/832d8829-1b55-4367-b04d-9f198db9d058.png" />

## 9 Aug 2026
For the initial code implementation, I first drew on and adapted portions of the image recognition code from our course. I first created the necessary folders and files, and then got ready to add the code to them, just following the steps. The code I've written so far is mostly based on the Week 4 course material, but I've replaced the image sources and want to train the model to recognize content related to “pareidolia.”      
First thing today was finishing the code for the first section, which trained the model to recognize “pareidolia happy” as a happy emotion. I ran into a few issues along the way—I had started working on it without properly setting up the code environment, so I resolved the problem by asking Gemini AI for help. 
Here’s a link to my conversation with Gemini AI: https://share.gemini.google/4eg4o8JqNFHU  
The images below show the process of writing the code.  
<img width="1755" height="752" alt="image" src="assets/6ec33fb7-7c53-4d27-bc7f-20fc5c97222c.png" />
<img width="1531" height="1167" alt="image" src="assets/2f800f0d-c5c0-4c98-93c5-cdf387724789.png" />
<img width="1592" height="1183" alt="image" src="assets/cb1611b6-396d-4345-b3da-9585142119b7.png" />  
<img width="1718" height="1174" alt="image" src="assets/fd3f4306-2256-4d71-9a3f-7cc276cf03e4.png" />

## 11 Aug 2026
### Download images and Dataset Creation
I uploaded more images of “inanimate objects” expressing the emotions of sadness, anger, and fear so the machine could learn from them.
The process is shown in the images below:  
Making machine learning “sad”:  
<img width="1578" height="1071" alt="image" src="assets/29328ad8-185d-44cf-9191-50186acd2fa4.png" />
<img width="1629" height="1093" alt="image" src="assets/bc395c52-9c40-4fe0-8fdc-805e7abb5ce9.png" />
<img width="1198" height="1056" alt="6df606386f864fea3ae287f539726ca" src="assets/da845738-a524-4be9-8e59-456167fdf21f.png" />

Making machine learning “fear”:  
<img width="1597" height="1165" alt="image" src="assets/9990462b-cfbd-4071-8df6-585caaa12ebe.png" />
<img width="1179" height="1116" alt="8199c89baca82a64db6ea64719a02cc" src="assets/02ba509b-8bfa-4b44-a32b-7040c67554ba.png" />
While uploading, the letter “f” in “fear” caused ambiguity when naming the file. I asked Gemini AI to help me resolve this issue. Here is the link to the conversation: https://share.gemini.google/6QmMCosylxep  

Making machine learning “mad”:  
<img width="1590" height="817" alt="屏幕截图 2026-08-31 191259" src="assets/96d81332-db47-4737-875e-915d0084a94c.png" />
<img width="1195" height="1135" alt="786defa4152b90e3e8269f4b1479a30" src="assets/808251ef-176f-403d-9a3e-4c262dc0c6a4.png" />  


## 15 Aug 2026
### Model Training
I adapted course templates and Implemented VGG11 transfer learning pipeline in 02_train_model.ipynb. Successfully trained the model across 4 emotion classes.
<img width="1018" height="995" alt="image" src="assets/4c771bd9-c464-4ec4-a86f-2ce2b018b955.png" />
<img width="1566" height="994" alt="image" src="assets/66cb9fff-675c-49ca-a05a-16fc0cb2675c.png" />
I encountered two minor issues with the code execution environment during operation, which were resolved with the help of Gemini AI. Here's the conversation link: https://share.gemini.google/mWxr4kG5uMVP

## 17 Aug 2026
### Adapt Streamlit app to load VGG11 model and Pareidolia emotion classes  
While running and improving the app.py code, I ran into some issues setting up the Streamlit environment. I asked Gemini AI for help (conversation link: https://share.gemini.google/bXgH0KrryeOg), but I still couldn’t resolve the issue where Streamlit wouldn’t download in VSCode. So I figured it out on my own and solved the problem by creating an environment in the Anaconda Prompt.  
<img width="1501" height="449" alt="4a8d0f8958c3a191dc6a33794a1959c" src="assets/9c60a508-329e-49cc-afbe-de6d76be08a7.png" />
<sup>Issues Encountered</sup>  
<img width="999" height="556" alt="image" src="assets/80934fde-1b1e-468e-ade1-e29350ce3541.png" />
<sup>Code Improvements</sup>  
![e38901e4792e1aac2f2bd88f9d07482](assets/48780dbe-cb2b-4560-911f-60e902a51f13.jpg)
<sup>Results of the Trial Run</sup>  
Following trial‑run testing, I identified several notable limitations. First, screen glare on my computer display caused webcam over‑exposure, making it difficult for the camera to capture the perceived facial‑like features of physical objects clearly. Second, few objects within my immediate surroundings exhibit clear, unambiguous face pareidolia effects. To interpret emotional readings from landscapes and general scene photographs, the image‑upload function therefore became a necessary component of the application.
<img width="1025" height="887" alt="605da8ed8118dba05b8a384258df964" src="assets/15fd4963-17a0-4dd4-8192-d9e900e648db.png" />
<sup>the exposure is too strong sometimes it's hard to make out its' expressions</sup>  

## 20 Aug 2026
In previous versions, the system used a single camera input method; after modifying the code, it was changed to support two input methods: camera input and image upload.  
<img width="1233" height="232" alt="f6c52d7b9d577ea144fdc9bd17bcce2" src="assets/5e5355c8-cb6d-4fff-bfae-1e33eca45f83.png" />
<sup>Initial code for a single-input camera</sup>  
<img width="1317" height="782" alt="image" src="assets/8f161548-4c0d-4de8-83be-802d11ccfa41.png" />
<sup>Code for the two modified input methods</sup> 
After testing this updated version of the system, I discovered a few new issues. First, the system’s accuracy in recognizing expressions still leaves something to be desired; second, some expressions do not convey a single, extreme emotion—they may instead reflect a mix of emotions; third, I had not trained the system on enough emotions, so it cannot accurately recognize certain others.  
![176e891e0a6221c45ac7cf6b5374812](https://git.arts.ac.uk/user-attachments/assets/1e0ccbb1-287f-4ff8-b76a-c90cef4cbf1e)
For example, in the first screenshot, it misidentified a toy dog with a neutral expression as “happy”; in the second screenshot, the data for the bell pepper actually shows relatively high proportions of both “mad” and “sad.”  
![d7e22d84e36adff4b89ef46d5582474](assets/54339cec-195d-4fc9-9e39-32b4432db5a5.jpg)


## 26 Aug 2026
Building on progress from the previous development phase, I have identified an issue: recognition results cannot be crudely split into the four basic emotions of “happy, mad, sad and fear", as this classification approach is incomplete. Some images display a mixture of multiple complex emotions, while many others convey feelings that fall outside the scope of these four basic emotions. Only a subset of samples can be categorised within this four‑emotion framework. For this reason, I have decided to iteratively refine this recognition system to give it more human‑like expressiveness and intelligence.  
<img width="1226" height="554" alt="image" src="assets/bd9e23a3-69eb-41b4-b716-3127e7eff92f.png" />
<sup>Images that are hard to describe in terms of "happy, mad, sad, or fear"</sup>  
So I continued to search online resources and literature, and discovered another, more specific term used to describe emotions: “the Seven Emotions and Six Desires.”  
Its official explanation is as follows: “The Seven Emotions and Six Desires” is a term in traditional Chinese culture used to describe human emotions and desires. The “Seven Emotions” typically refer to the seven innate emotions of joy, anger, sorrow, fear, love, hatred, and desire; in traditional Chinese medicine theory, these are adjusted to joy, anger, worry, thoughtfulness, grief, fear, and shock. The concept of the “Six Desires” was first proposed in the *Lüshi Chunqiu* and the *Liji: Liyun*; Gao You of the Eastern Han Dynasty interpreted them as desires related to life, death, the ears, the eyes, the mouth, and the nose. The Buddhist *Great Treatise on the Perfection of Wisdom* defines them as six types of sensual desires, such as desire for form and desire for appearance; later scholars further summarized them as the desires for sight, sound, scent, taste, touch, and thought.  
Consequently, I decided to use the “seven emotions” from “Seven Emotions and Six Desires” (namely, **happy, mad, sad, fear, love, hate, and desire**) to serve as the imaginative emotions that complete the range of emotions for inanimate objects.  
<img width="1529" height="496" alt="f2c55ac6cc72af27a83dc9a4bd2e5a0" src="assets/cfb07658-6cf1-4bf9-8261-969799309782.png" />
### Overcoming Technical Roadblocks & Finalizing the 7-Emotion App
**Teaching Machine Learning to Recognize Emotions Like “Desire, Hate, and Love”：**  
Just like before, collect a set of images representing these three emotions, then feed them to the machine so it can learn from them. The process is shown in the figure:  
<img width="1485" height="960" alt="image" src="assets/9468083e-1402-41ad-9830-f1074ca6a6c7.png" />
<img width="1483" height="957" alt="e267fabeb2e819b1210c242bd9d6b0c" src="assets/adb1797e-8b1a-4214-a189-7964b5d6b989.png" />
<img width="1146" height="951" alt="9ddd908a4f1fb32d5ae4f3eab606272" src="assets/e0ef191d-a449-4748-802a-628413c12e28.png" />
I successfully trained the machine to recognize seven different emotions associated with “face pareidolia.”  
<img width="1653" height="1044" alt="image" src="assets/9e351962-4fba-40f0-bdc3-3fcfdb86774d.png" />
However, when training the expanded model on the seven new‑emotion dataset, I encountered a critical technical issue. The large footprint of the VGG11 model, coupled with the enlarged dataset, overloaded my computer and triggered a full‑on system crash. I temporarily lost access to VS Code, and GitHub Desktop also became unresponsive.  To resolve this, I optimized my training environment:  
First, I updated the .gitignore file with assistance from Gemini AI to exclude the data/ and gallery‑dl/ folders, ensuring only lightweight source code were tracked. (Link: https://share.gemini.google/pVD3IyfP6Yf0)  
<img width="876" height="588" alt="image" src="assets/2a4cc410-7739-4c04-934f-1ff5af7c124b.png" />  
Then I adjusted the PyTorch training parameters, reducing the batch_size from 16 to 4 to substantially reduce memory usage. And I carefully re‑ran the training process step‑by‑step, the model successfully completed all 10 epochs without crashing.  
<img width="1387" height="948" alt="image" src="assets/9fdca437-2e93-4613-ac9e-5d7393d53dfa.png" />  
Finally, I updated 03_app.py to support the seven new classes. I encountered environment‑variable‑related issues where the terminal failed to recognise Streamlit. I resolved this by directly activating my base environment via Anaconda Prompt and launching the application from there.  
<img width="1774" height="1043" alt="image" src="assets/3330a1b0-b4d1-422a-b75c-a06b065e6a47.png" />  

<img width="1247" height="934" alt="image" src="assets/9052958c-4ec3-4732-bedb-ad9acd4e1890.png" />
<sup>Modify CLASS_NAMES to include a collection of the seven emotions</sup>   

The final version of the webcam footage：
![7f4cb187699eacdb93a66d9070e107b](assets/f49782b4-5aef-4ec8-8e7a-3675fba6b818.jpg)
The final outcome of the image upload version：  
![61a030903ac4dc5a271ed0f2ba3e8ab](assets/7b2627d3-26a5-4c8c-a537-2688e42053f9.jpg)  



## 27 Aug 2026
### Critical Reflection
The model frequently misclassifies images meant to represent "love" and "desire" as "happy": 
<img width="966" height="1561" alt="0856898718409ffe698bd52b35e3983" src="assets/76e4406f-44ea-4f99-8c52-700e8577c32b.png" />  
However, it can still recognise exaggerated pareidolia facial features.
![e66953c9b835ab100c719d2bbe38d86](assets/7ac0afef-0fb7-4b2a-a40e-f1d5e32e53f2.jpg)

---

Today, I performed code refinement and refactoring, renamed source‑code files and reorganised the codebase to achieve a clearer, more compact overall structure.  
<img width="523" height="908" alt="6d226488d2841ac7cc4574dee5f644a" src="assets/12acda87-972c-4a73-884c-82fe85450aa0.png" />  
During this work, a key insight emerged: **the Pinterest boards corresponding to distinct emotion categories were originally identified and labelled entirely by me manually**. As a result, the model inevitably carries forward my personal intentions, viewpoints and biases when performing emotion classification. It is therefore a highly subjective system, rather than a purely objective one. This observation brought to mind Kate aCrwford’s book *The Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. At its core, artificial intelligence acts as a mirror; classification biases embedded within contemporary AI training datasets are reflections of human perception — in this case, my own.

