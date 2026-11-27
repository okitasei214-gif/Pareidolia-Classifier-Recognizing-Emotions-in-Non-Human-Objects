# Pareidolia Classifier: Recognizing Emotions in Non-Human Objects

Link to weblog: weblog.md 
Link to video: https://youtu.be/mBEE7Sstcx0

# Introduction
My dataset uses no human faces, consisting instead of imagery such as "outlets that look like they're smiling," "clouds that look angry," and "tree bark that looks melancholy". Drawing on "face pareidolia", I trained a machine‑learning model to identify emotions in these inanimate objects.  
My motivation is personal and emotional: I aim to interpret the perceived "feelings" of meaningful non‑human objects from my everyday surroundings. The final‑project objective is to develop a PyTorch‑powered interactive classification system with transfer learning. It detects seven emotions from uploaded images and real‑time webcam input, acting as a creative lens to read emotional states in objects I care about.

# Related technical and/or creative work
This project draws heavily on the concept of **face pareidolia** — the human tendency to perceive facial features within inanimate objects.  
Furthermore, this classification model is shaped significantly by my subjective manual emotion labelling: I personally curated all dataset images and assigned emotion labels based on **the Seven Emotions** from traditional Chinese culture. This resonates with critical theories concerning AI bias. As Crawford (2021) argues, artificial intelligence functions as a mirror, reflecting the perspectives and biases that human creators embed within training datasets.  

# Summary of design and development process
This project involved iterative dataset construction, model optimisation, and interface development. I began by manually curating emotion-related inanimate object imagery from Pinterest, starting with four basic emotions then expanding them to seven complex emotions. Following this, I implemented a VGG11 transfer learning pipeline adapted from existing course templates, resolving critical system crashes through targeted PyTorch parameter optimisation. Finally, I developed and iterated on a Streamlit application, upgrading the initial single webcam-input prototype into a dual-tab interactive system that supports both real-time webcam capture and image file uploads.  

# Summary of final version
At the time of submission, the final version is a fully functional, local Streamlit web application. It features a professional dual-tab interface allowing users to either take a photo with their webcam or upload a local image file.   
The backend runs a fine-tuned VGG11 PyTorch model that classifies the object into one of 7 emotion categories and outputs the probability distribution. In terms of scope and performance, the system works well with clearly defined pareidolia images.   
However, there are still some limitations regarding what does not work perfectly (as detailed in my [Weblog](weblog.md)). First, it struggles with highly ambiguous images or objects that convey a mix of conflicting emotions. Second, the size of my training dataset is likely too small. Because of the limited number of training images, the system finds it difficult to distinguish between co-existing or visually similar emotions. For example, the model may misclassifies images meant to represent "love" as "happy." This suggests that the model hasn't been provided with enough distinct visual examples to accurately separate these nuanced feelings.

# Evaluation
Overall, the project successfully accomplished my primary objective: building a functional, custom emotion classifier for inanimate objects.  
The VGG11 model successfully trained across 10 epochs on the 7-emotion dataset. To evaluate the model's real-world performance, I tested it using personal items and everyday objects. The table below illustrates a selection of these test cases, comparing my human perception with the model's quantitative probability outputs:  
| Test Subject     | Human Perception (Expected) | Model Prediction (Top 1) | Probability Breakdown (Top 2 Emotions) | Evaluation Notes                                                      |
|------------------|-----------------------------|--------------------------|----------------------------------------|-----------------------------------------------------------------------|
| Smiling Coffee   | Happy                 | Happy                    | Happy (99.9%), Desire (0.1%)                 | High accuracy on well‑defined, traditional pareidolia shapes.         |
| Plush Toy Cat    | Neutral               | Happy                    | Happy (72%), Others (28%)              | The model forces a neutral object into an extreme category.           |
| Cut Bell Pepper  | Hate / Mad                   | Mad / Fear                 | Mad (73%), Fear (27%)                   | Demonstrates the presence of mixed emotions in single objects, but not accurate.      |
| A house with a massive doorway  | Fear                | Fear                     | Fear (93%), Others (7%)                  | Good recognition of aggressive/intense visual patterns.               |  
  
Qualitative Evaluation:  
The quantitative data in the table reveals a crucial insight about the model's capabilities and limitations. The system performs well with obvious, highly structured pareidolia examples, confidently and accurately classifying the smiling coffee and the house with a massive doorway. However, it struggles significantly with nuance. For instance, when presented with the neutral expression of a plush toy cat, the model was forced to place an emotionless object into an extreme category (happy). Furthermore, the cut bell pepper test highlights the challenge of mixed emotional states; while the model detected strong negative emotions (mad and fear), it failed to fully align with the human expectation of "hate." This demonstrates that forcing ambiguous visual data into rigid, single-label categories strips away emotional complexity, proving that genuine human pareidolia is far more subjective and layered than a standard classification framework.  
  
# Reflection and conclusion
I'm proud of how this final project turned out, because I overcome severe technical roadblocks, and transforming a basic code template into a dual-input app with a 7-emotion classifier.  
A major critical reflection from this project is the subjectivity of machine learning. Because I manually selected and categorized the Pinterest images used for training, the model inevitably inherited my personal biases regarding what a "sad" tree or a "desiring" object looks like. As Kate Crawford argues, AI classification systems are essentially mirrors of their creators' perceptions and the politics of their datasets. My model does not objectively detect emotion; it merely mimics my perception.  
If I were to continue working on this project, I would implement multi-label classification. Instead of just pick one emotion, I would train it to output a spectrum (like 60% sad, 40% mad), which would be more accurately reflect the complex face pareidolia.  

# Repository structure and instructions for running
**Repository Structure**
01_pareidolia_dataset_builder.ipynb: The Jupyter Notebook used to scrape, crop, and build the pareidolia image dataset across 7 categories.
02_emotion_model_training.ipynb: The notebook containing the PyTorch VGG11 transfer learning pipeline, memory optimization settings, and the training loop.
03_app.py: The Streamlit frontend app code containing the dual-tab UI layout and the model inference logic.
model_final.pt: The final trained weights for the VGG11 model.
weblog.md: Detailed documentation of my daily development process, testing evidence, and debugging steps.
.gitignore: Configured to exclude heavy image folders (data/ and gallery-dl/) to ensure smooth repository tracking.  
<img width="507" height="1002" alt="image" src="assets/3660e092-7699-41ce-aff3-1bf8b601f88b.png" />  
**Instructions for Running**
1. Open your Anaconda Prompt.
2. Navigate to the project directory: cd /d "PATH_TO_PROJECT_DIRECTORY(Mine is E:\1A学校作业\creative making\WhereLightShatters\EMI-Project-RuoxinZhou)"
3. Ensure you have the required libraries installed in your active environment: pip install streamlit torch torchvision pillow
4. Launch the Streamlit application: streamlit run 03_app.py
5. Then a browser window will automatically open, where you can interact with the classifier via webcam or file upload.


# Use of external resources
## Statement on use of AI tools
During project development, I used Google Gemini AI to assist with code debugging and resolving environment related issues. Links to these specific AI consultation conversations are fully documented in my weblog.  

## Use of other third-party resources
**Course Code Templates:** The base machine learning workflow was adapted from the Week 4 course materials `week-4/01_download_images.ipynb`. I modified these templates to add a VGG11 transfer learning model and build a dual-input user interface.  
**Train the Model:** I used the built‑in pre‑trained VGG11 model from the torchvision.models library.    
**Streamlit Framework:** It's adapted from the Week 4 course materials `week-4/04_run_classifier_in_streamlit_app_webcam.py`. To expand the app's functionality, I used Google Gemini AI to help me modify the original single-camera code into a dual-input, allowing the system to support both webcam capture and local image uploads. Furthermore, after expanding the project to a 7-emotion framework, I manually modified the template code to update the `CLASS_NAMES`.  

# References
Pareidolia. (2025, November 17). *Psychology Today*. Retrieved August 3, 2026, from https://www.psychologytoday.com/us/basics/pareidolia  

Baidu Baike. (n.d.). *Xi‑Nu‑Ai‑Ju [Four Emotions]*. Retrieved August 5, 2026, from https://baike.baidu.com/item/%E5%96%9C%E6%80%92%E5%93%80%E6%83%A7/53487214  

Baidu Baike. (n.d.). *Qi‑Qing‑Liu‑Yu [Seven Emotions and Six Desires]*. Retrieved August 26, 2026, from https://baike.baidu.com/item/%E4%B8%83%E6%83%85%E5%85%AD%E6%AC%B2/6156  

Crawford, K. (2021). *The Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. Yale University Press.  





