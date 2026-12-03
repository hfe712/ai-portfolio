AI Integration Portfolio (this website)

Hunter built this website to demonstrate practical AI integration skills. It is written in Python with Streamlit, with source code on GitHub. Each page integrates a different AI provider and shows a different integration pattern.

Claude chatbot (Anthropic)

A conversational chatbot built on the Anthropic API. It streams Claude's replies word by word, keeps conversation history in session state (the API itself is stateless, so the full conversation is sent with each request), and uses a system prompt to set the assistant's behavior. It caps reply length, question length, and messages per visitor to keep costs predictable.

Resume assistant with function calling (Google Gemini)

An assistant that answers questions about Hunter by calling Python functions instead of relying on memorized text. Gemini receives only each function's name, parameters, and description, decides which functions to call, and Hunter's code runs them and returns the results. Hunter wrote the function-calling loop himself rather than using the SDK's automatic mode, so the page can show visitors every function call and its result. The page also retries temporary errors with exponential backoff and rolls the conversation back cleanly if a request fails partway through a function call.

Document Q&A with retrieval-augmented generation (OpenAI)

A RAG system built from scratch without a framework. Documents about Hunter are split into chunks by section, converted into embeddings with OpenAI's embedding model, and searched by cosine similarity to find the passages closest in meaning to each question. Only those passages are sent to the model, which answers from them and cites its sources. The page shows each retrieved passage and its similarity score. The index rebuilds automatically when a document changes.

Engineering practices

API keys are kept out of source code using Streamlit's secrets management and are excluded from Git. Every page limits usage per visitor, handles API errors gracefully, and uses cost-efficient models suited to a public demo. Development uses Git and GitHub with small, descriptive commits.