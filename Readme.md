---------------------INSIGHTDOC-----------------
1. Project ka main idea aur overall workflow
InsightDoc ek AI-Powered Document Learning Assistant hai, jiska purpose lengthy PDF documents ko interactive learning resources mein convert karna hai. User PDF upload karega aur system us document se text extract karke uski summary, important concepts, document-based questions aur customizable quizzes provide karne ki direction mein kaam karega. Is project ko develop karne ke liye humne pehle AI features banane ke bajay document-processing foundation par focus kiya, kyunki agar PDF se information sahi tarah extract nahi hogi, toh uske basis par generate hone wali summary, answers aur quizzes bhi unreliable ho sakte hain. Isliye humne project ko modules mein divide kiya: PDF reading, text cleaning, text chunking, embeddings, vector search aur phir AI-based features. Abhi hum initial backend pipeline develop aur test kar rahe hain; complete application abhi ready nahi hai.


#firststep
InsightDoc/
├── backend/
│   ├── venv/
│   └── pdf_reader.py
│
├── frontend/
│
└── data/
    └── OS_Notes.pdf

Isme ek virtual environment create kra basically jo ki sirf issi project k liye libraries or other necesiitty req installed krega. this is helpful when like 2 project he tumhre folder me to usme agr venv use nhi hua hoga to conflict hoskta he 2 files k bich me.

# in pdf_reader.py

we have used PyMuPDF jo ki ek Python library hai jo PDF aur other document files ko read, extract, manipulate aur process karne ke liye use hoti hai.For example, agar user InsightDoc mein ye PDF upload karta hai: Machine Learning Notes.pdf
PyMuPDF us PDF ko open karke uske pages ka text, images, metadata etc. extract kar sakta hai.

-->but faced an issue in this ki vo PyMuPDF installed hai but VS Code says Import "pymupdf" could not be resolved jb usme code likha mene:
so, what i did to tackle such situation-----

--path tk pauchi phle
cd InsightDoc
cd backend
 .\venv\Scripts\Activate.ps1   

1. terminal me venv k andr mene check kraa ## python -m pip show PyMuPDF 
2. isme se mujhe info mili or location mili then usse mene interpreter nikala like
Location:  C:\Users\DIKSHA RAWAT\OneDrive\Desktop\InsightDoc\InsightDoc\backend\venv\Lib\site-packages
toh corresponding Python interpreter hoga: C:\Users\DIKSHA RAWAT\OneDrive\Desktop\InsightDoc\InsightDoc\backend\venv\Scripts\python.exe

3. to iss location interpreted ko mene ctrl+shift+p se select interpreter khola usme enter interpreter path me dala to vo sb sahi hogya


> then return the code to verify if it is working on sample pdf

----> Here i used pymupdf and its ocr technology

>OCR ek technology hai jo PDF/image ke andar dikh rahe text ko identify karke usse machine-readable text mein convert karti hai.OCR (Optical Character Recognition) is a technology that extracts machine-readable text from images or scanned PDF pages. It is required when a PDF does not contain an actual text layer. In InsightDoc, OCR can be used as a fallback for scanned PDFs so that their content can be processed for summarization, question answering, embeddings, and other NLP tasks.

----> code written in **pdf_reader.py**

Ye code ek scanned/image-based PDF ke har page ko high-resolution image mein convert karta hai, OCR ke through us image se text extract karta hai, saare pages ka text combine karta hai, aur finally us text ko extracted_text.txt file mein save karta hai.

 **Used_libraries_and_all**

1. pymupdf: file handling.PDF ko open/read karne ke liye.

2. pytesseract: Python ka wrapper hai Tesseract OCR engine ka.Humare PDF ka page agar image hai, toh PyMuPDF directly us image ko text nahi bana sakta.Tesseract OCR image ko dekhta hai aur usme jo characters hain unko recognize karta hai.

3. PIL/Pillow: Yahan hume PDF page ko image mein convert karne ke baad us image ko PIL format mein open karna hai.OCR ko image dene ke liye ye useful hai.

4. io: Yahan iska use memory ke andar image bytes ko temporarily handle karne ke liye ho raha hai.

📝 PDF Extraction Testing —
InsightDoc ke PDF processing module ko general aur reliable banane ke liye different types of PDF content par extraction testing ki gayi. Sabse pehle PyMuPDF (pymupdf) se direct text extraction test kiya gaya, jisme text-based PDF ke liye page.get_text() use kiya gaya; lekin image/scanned PDFs mein text empty ya bahut kam mila. Isliye PDF pages par images detect karne ke liye page.get_images() test kiya gaya aur ye observe kiya gaya ki kuch PDFs completely scanned nahi hote, balki ek page ke andar multiple screenshots, code images, graphs, maps aur tables embedded ho sakte hain. Iske baad OCR (Optical Character Recognition) ke liye pytesseract aur Pillow use kiye gaye. Whole-page OCR aur individual embedded-image OCR compare kiya gaya, jisme image-heavy PDF ke liye individual images par OCR zyada useful mila. OCR quality improve karne ke liye high-resolution rendering (Matrix(4,4)), grayscale preprocessing aur thresholding bhi test ki gayi. Grayscale se significant improvement nahi mila aur thresholding kuch images ko better karne ke bajay kai cases mein worse kar rahi thi, isliye inhe default processing mein blindly apply nahi karne ka decision liya gaya. OCR output ke liye character count, alphanumeric ratio aur Tesseract confidence score bhi test kiye gaye. Testing se conclude hua ki confidence aur quality metrics signals hain, perfect correctness guarantee nahi. Final approach isliye hybrid PDF extraction rakhi gayi hai: native PDF text ko preserve karna, embedded images ko identify/extract karna, un images par OCR apply karna aur OCR confidence store karna. Is approach ka purpose kisi ek specific PDF ko handle karna nahi, balki text PDFs, scanned PDFs aur mixed PDFs jaise different document types ke liye reusable foundation banana hai.

# now, what is actual happening in pdf_reader.py
This file extracts useful information from a PDF, including:

----->Native text: Text already available in the PDF's text layer.
----->Embedded images: Images stored inside a PDF page.
----->OCR text: Text recognized from those extracted images.
------>OCR confidence: A score indicating how confident Tesseract is in recognizing the text.


>Complete execution flow of pdf_reader.py

extract_pdf(pdf_path) call hone par:

PDF open hoti hai.Empty pages list create hoti hai.Har PDF page select hota hai.extract_page() native text extract karta hai.
extract_page_images() embedded images ki list banata hai.Har image ka data extract hota hai.extract_image_text() image ko open karke OCR text aur confidence calculate karta hai.
Image metadata aur OCR result structured dictionary mein store hote hain.Page ka result pages list mein add hota hai.PDF close hoti hai.Complete pages list return hoti hai.

9. Final output kaisa milega?

Jab tum extract_pdf("../data/ASSIGNMENT.pdf") call karogi, toh function ek Python list return karega.

Illustrative example:

[
    {
        "page_number": 1,
        "native_text": "Assignment 2",
        "images": [
            {
                "image_number": 1,
                "xref": 25,
                "width": 1200,
                "height": 600,
                "extension": "png",
                "ocr_text": "import pandas as pd",
                "confidence": 91.5
            }
        ]
    },
    {
        "page_number": 2,
        "native_text": "Question 2",
        "images": []
    }
]

Note: Ye sample output hai, actual output nahi.

Is example mein:

Page 1 ka native text "Assignment 2" hai.Page 1 mein ek embedded image mili.
Image se OCR ne "import pandas as pd" recognize kiya.OCR ka average confidence 91.5 hai.
Page 2 mein native text mila, lekin embedded images nahi mili.Agar PDF mein text aur images dono hain, toh function unhe separate fields mein preserve karta hai.


## Text Cleaning — text_cleaner.py
        
# Some importants:
>re Python ki built-in library hai. Ye text mein patterns ko match aur replace karti hai. Humne re.sub() se multiple spaces aur extra blank lines reduce ki. Ye formatting clean karti hai, lekin OCR se hui spelling mistakes ko automatically correct nahi karti.

>strip(): String ke beginning aur end se extra whitespace remove karta hai.
>split(): Text ko whitespace ke basis par parts mein divide karta hai. Humne chunking mein words obtain karne ke liye use kiya.

PDF se raw text milne ke baad humne text_cleaner.py banaya. PDF extraction aur OCR ke output mein unnecessary spaces, extra blank lines aur inconsistent whitespace ho sakti hai, jo further text processing ko difficult bana sakti hai. Isliye humne Python ki built-in re library use ki, jo regular expressions ke through text patterns ko identify aur replace kar sakti hai. clean_text() function multiple spaces aur tabs ko reduce karta hai, lines ke beginning aur end ki extra whitespace remove karta hai aur excessive blank lines ko limit karta hai. combine_page_text() ek page ka native text aur uski images se aaya OCR text combine karta hai, jabki clean_extracted_pages() complete PDF ke pages ko process karke page-wise cleaned text return karta hai. Humne test_text_cleaner.py se verify kiya ki 7 pages ka cleaned output generate ho raha hai aur text page number ke saath preserve ho raha hai. Ek important limitation ye hai ki cleaning sirf formatting improve karti hai; ye OCR ki spelling mistakes ya broken code ko automatically correct nahi karti. Saath hi, native text aur OCR text mein duplicate content aa sakta hai, aur images ka OCR order hamesha original visual reading order se match nahi karega. Abhi humne basic cleaning establish ki hai, advanced layout reconstruction nahi.


## Text Chunking — text_chunker.py:
>Chunk: Document ke text ka ek chhota section. Humne text_chunker.py mein har chunk ko maximum 200 words ka banaya. Large documents ko smaller units mein divide karne se relevant sections retrieve karna easier ho sakta hai.

>Overlap Consecutive chunks ke beech repeat hone wale words. Humne 40 words ka overlap rakha, taaki chunk boundaries par context loss kam ho.
Example: Chunk 1 mein words 1–200 aur Chunk 2 mein words 161–360. Dono mein 40 words common hain.

>Source-page tracking: Har chunk ke saath original page numbers preserve karna. Agar ek chunk Pages 3 aur 4 ka content contain karta hai, toh uske source_pages mein [3, 4] ho sakta hai.

Isse future Ask PDF feature mein source references dene mein help milegi.
Cleaned text ko humne text_chunker.py ke through chhote sections mein divide kiya, jinhe chunks kehte hain. Large documents ko chhote pieces mein divide karna useful hai, kyunki baad mein hum har chunk ki embedding generate karenge aur user ke question ke liye relevant chunks search karenge. Humne initial configuration mein chunk_size=200 aur overlap=40 rakha. Iska matlab ek chunk mein maximum 200 words hote hain aur next chunk mein previous chunk ke last 40 words repeat hote hain. Overlap ka purpose consecutive chunks ke beech context preserve karna hai, taaki information chunk boundaries par abruptly separate na ho. text_chunker.py cleaned page-wise text ko process karta hai aur har word ke saath uska source page number temporarily associate karta hai. Isse har generated chunk mein unique source pages preserve kiye ja sakte hain, jo future mein Ask PDF ke answers ke saath page references dene mein useful hoga.
test_text_chunker.py ke output mein hamari 7-page test PDF se 4 chunks generate hue: 
pehle teen chunks mein 200 words each aur last chunk mein 42 words the. Ye expected hai, kyunki final chunk mein sirf remaining words the. Current implementation simple word-based chunking use karti hai; ye paragraphs, headings ya semantic boundaries ko specifically detect nahi karti. Ye initial version hai, jise document types aur retrieval results ke according future mein improve kiya ja sakta hai.

##Sentence-BERT Embeddings
>Machine Learning mein model data se patterns learn karta hai. Pretrained model pehle se training complete karke aata hai, isliye hum use basic text embeddings generate karne ke liye directly use kar sakte hain.

>Sentence-BERT sentence ya text passage ko numerical vector mein represent karne ke liye use hota hai. Humne sentence-transformers Python library install ki aur model load kiya.

>Embedding aur vector:: Embedding numbers ki ek ordered list hoti hai jo text ke semantic meaning se related information represent karti hai

InsightDoc mein humne pretrained all-MiniLM-L6-v2 select kiya.
Chunking ke baad humne Sentence-BERT embeddings ka concept aur implementation start kiya. Embedding text ki numerical representation hoti hai, jise model generate karta hai aur jo text ke semantic meaning se related information encode karti hai. Humne sentence-transformers library install ki aur all-MiniLM-L6-v2 pretrained model load karke test_embeddings.py mein teen sample sentences par test kiya. Is library ko install karne par PyTorch (torch), Transformers aur doosri dependencies bhi install hui. Model ko pehli baar load karte waqt Hugging Face Hub se files download hui aur terminal mein unauthenticated request warning aayi. Ye warning error nahi thi, aur model successfully load hua. Output mein Number of sentences: 3 aur Embedding shape: (3, 384) mila. Iska matlab model ne teen sentences ko process kiya aur har sentence ke liye 384-dimensional vector generate kiya. Jo long array output mein dikh raha hai, woh pehle sentence ki embedding hai. Har number ka alag se human-readable meaning samajhna zaroori nahi; important baat ye hai ki model text ko ek consistent numerical vector mein represent karta hai. Abhi humne sample sentences par embedding generation successfully test ki hai, lekin actual PDF chunks ke embeddings aur vector search ko integrate karna abhi baaki hai.

#Cosine similarity
Cosine Similarity ek technique hai jo measure karti hai ki do vectors ek-dusre se kitne similar hain, unki direction compare karke.Common range -1 se 1 hota hai.
Example:
Sentence 1: "Machine learning learns patterns from data."
Sentence 2: "AI systems identify useful patterns."
Dono sentences ka meaning related hai, isliye inki semantic similarity relatively high ho sakti hai.

Sentence 3: "I enjoy reading novels."
Ye pehle sentence se meaning mein different hai, isliye similarity relatively low hone ki expectation hai.

** InsightDoc mein iska use kyun hoga?
Jab user PDF se related question poochega, jaise "Machine learning kya hai?", toh:
1. Question ka embedding generate hoga.
2. PDF ke chunks ke embeddings se question compare hoga.
3. Cosine similarity relevant chunks identify karne mein help karegi.
4. Relevant chunks ko answer generate karne ke liye LLM ko diya ja sakega.

=> test_embeddings.py
Is file mein humne Sentence-BERT model load karke sample sentences ko 384-dimensional embeddings mein convert kiya. Ab cosine similarity se un embeddings ko compare kar rahe hain. Ye ek testing file hai, jiska purpose embeddings aur similarity ko samajhna hai. Abhi hum actual PDF chunks par embeddings generate nahi kar rahe; woh agla step hoga.


# generate_embedding.py
Ye file tumhare existing PDF reader, text cleaner aur text chunker ko Sentence-BERT ke saath connect karti hai. Ye PDF se text extract karti hai, use clean karti hai, chunks banati hai aur har chunk ka embedding generate karti hai. Filhaal embeddings memory mein hain; humne abhi unhe save nahi kiya hai aur na hi FAISS search implement kiya hai.

For example, agar 4 chunks generate hote hain, toh expected embedding shape (4, 384) hogi. Tumhari actual shape chunks ki count par depend karegi.

Now, next thing is this is embedding generate hone ke baad agr program close hogya to vo RAM se remove hojta hai. So, in order to save it we use:

embeddings.npy — saare numerical embedding vectors.
chunks.json — chunk ka text, chunk ID aur original PDF page numbers.

adding required code of this in generate_embedding.py........... and by this we get a storage folder in backend containing embeddings.py and chunks.json



# FAISS: Vector Database/ Search Library
FAISS (Facebook AI Similarity Search) ek library hai jo numerical vectors mein similarity search efficiently perform karti hai.

Abhi humare paas embeddings.npy mein 7 vectors saved hain. Lekin humein in vectors mein efficiently search karna hai.

FAISS in vectors ka ek searchable index banata hai.

Example:

User question: "What is AI?"

FAISS question embedding ko stored chunk embeddings se compare karega aur most similar chunks find karega.

Important distinction:
- NumPy file: embeddings store karti hai.
- FAISS index: embeddings par similarity search karne mein help karta hai.
- JSON file: corresponding chunk text aur page references provide karti hai.

2. Similarity metric: Cosine Similarity
Hum cosine similarity use karenge.
Cosine Similarity = A.B/|A||B|

FAISS mein cosine similarity ke liye hum vectors ko normalize karke IndexFlatIP use karenge.

=====>for this we have 

** search_faiss.py **

Purpose: Is file ka use terminal ke through PDF ke andar relevant information search karne ke liye kiya jata hai.

Is file mein humne ye functionality implement ki:
1. faiss.read_index() se previously saved FAISS index load kiya.
2. json.load() se chunks.json file load ki.
3. Sentence-BERT model load kiya.
4. input() se user ka question receive kiya.
5. model.encode() se question ko 384-dimensional embedding mein convert kiya.
6. faiss.normalize_L2() se question embedding normalize ki.
7. index.search() se top 3 most relevant chunks retrieve kiye.
8. Matching chunk ka text, ID, page number aur similarity score display kiya.
Example:

User question:

What is the AI Health Monitoring System?

Output mein:
- Relevant chunk ID
- Source PDF pages
- Similarity score
- Retrieved text
display hota hai.

Important concepts:
- faiss.read_index() – Saved FAISS index load karta hai.
- model.encode() – Text ko numerical vector mein convert karta hai.
- index.search() – Similar vectors search karta hai.
- top_k – Kitne relevant results retrieve karne hain.
File summary: Ye file manually PDF-based semantic search perform karne aur retrieval results inspect karne ke liye hai.



# retrieval_service.py:: Reusable Retrieval Logic
Purpose: Search functionality ko reusable Python function mein convert karna, taaki future mein FastAPI aur other backend modules ise directly use kar sakein.

Is file mein humne:
1. FAISS index load kiya.
2. Chunk metadata JSON file se load ki.
3. Sentence-BERT model load kiya.
4. search_chunks() naam ka function create kiya.
5. Function mein user question aur top_k parameter receive kiya.
6. Question embedding generate ki.
7. FAISS se relevant chunks search kiye.
8. Results ko Python dictionary ki list ke form mein return kiya.

Important function:  def search_chunks(question, top_k=3):

question: User ka question.
top_k: Kitne relevant chunks retrieve karne hain. Default value 3 hai.

function result format:
{
    "rank": 1,
    "chunk_id": 3,
    "source_pages": [6, 7],
    "similarity_score": 0.5679,
    "text": "Sentiment140 dataset..."
}
Model ko function ke bahar kyun load kiya?

Taaki model ek baar load ho aur multiple questions ke liye reuse ho sake. Har question par model reload karna computationally expensive hota.


# test_retrieval.py — Automated Testing


# RAG (Retrieval-Augmented Generation)
RAG ek technique hai jisme AI model answer generate karne se pehle kisi external source se relevant information retrieve karta hai.
Retrieval: PDF mein se question se related information search karna.
Augmented: Retrieved information ko AI model ko context ke form mein dena.
Generation: AI model us context ki help se answer generate karta hai.

=>InsightDoc mein RAG kaise work karega?
..When pdf uploade, question is asked...
then, through 
Retrieval: Question ka embedding generate hoga aur relevant PDF chunks search honge.
Augmentation: Retrieved chunks aur user question ko ek prompt mein combine karenge.
Generation: AI model provided context ko understand karke answer generate karega.

*RAG ki zaroorat kyun hai?

Normal LLM apni training knowledge se answer de sakta hai, lekin zaroori nahi ki usse user ki uploaded PDF ka content pata ho. RAG PDF se relevant information provide karta hai, jisse answer document-grounded ban sake.

Important: RAG hallucination ko reduce kar sakta hai, lekin completely eliminate nahi karta. Isliye hum model ko instruction denge ki agar answer PDF mein nahi hai, toh clearly bole ki information available nahi hai.


# GROQ
Groq ek AI inference platform hai jo cloud par Large Language Models run karne aur API ke through access karne deta hai.

Hum ise InsightDoc mein use karenge:
- PDF se relevant chunks FAISS retrieve karega.
- Groq API ko question aur retrieved chunks bheje jayenge.
- LLM un chunks ko read karke answer generate karega.
Important: Groq hamare PDF ko automatically search nahi karega. PDF search ka kaam hamara existing FAISS retrieval system karega.


# API Key kya hoti hai?
API key ek secret credential hoti hai jo application ko API service ke saath authenticate karti hai.


=>in backend we have config.py
config.py: This file manages the configuration of the InsightDoc backend. It loads environment variables from the .env file using python-dotenv and provides a reusable function get_groq_api_key() to access the Groq API key. It also handles missing API keys by raising an error.

os.getenv(): Environment variable read karna

test_config.py: This file tests whether the Groq API key is successfully loaded from the environment without exposing the secret key.


# Groq Client aur First API Request
New Concept: SDK kya hota hai?
SDK ka full form hai Software Development Kit.

SDK mein ready-made tools aur functions hote hain jo kisi service ko apne application mein integrate karna easy banate hain.

Humne groq package install kiya tha. Ye Groq ka Python SDK hai.

Iske through hum:
1. Groq client create karenge.
2. AI model ko prompt bhejenge.
3. Model ka response receive karenge.
Client ko tum ek communication object samajh sakti ho jo hamare Python application aur Groq API ke beech requests manage karta hai.
1. Which AI model will we use?
Groq currently lists openai/gpt-oss-20b as a production model. We'll start with this model for our project. Model availability can change, so we'll keep its ID configurable later.

# Groq Client: Ye ek connection establish karta hai jiske through hum apne Python project se Groq ke LLM model ko request bhej sakte hain.

Example: Suppose user asks: "What is Machine Learning?"

Hum apne Python code se ye question Groq model ko bhejenge, aur model response generate karke return karega.

** created a file named asllm_service.py
Is file mein mainly teen cheezein hongi:
1. Groq client initialize karna.
2. PDF ke relevant chunks ko context ke form mein prepare karna.
3. Question aur context ke basis par answer generate karna.
Hamari condition hogi ki LLM answer uploaded PDF ke content ke according hi generate kare.

File: qa_service.py

Purpose: This file integrates the semantic retrieval and LLM generation components to implement the Retrieval-Augmented Generation (RAG) pipeline.

Working:
1. Accepts a user's question.
2. Retrieves relevant text chunks using FAISS.
3. Combines retrieved chunks into a context.
4. Sends context and question to Groq LLM.
5. Generates a context-based answer.
6. Returns the answer along with source page references and similarity scores.
Concept: RAG (Retrieval-Augmented Generation)

RAG is a technique in which relevant information is first retrieved from an external knowledge source and then provided to an LLM to generate a context-aware response.





