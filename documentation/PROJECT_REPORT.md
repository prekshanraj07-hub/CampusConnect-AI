# CampusConnect AI — Project report
## 1. Problem statement
Students repeatedly ask campus offices about academic policies and facilities. The application retrieves approved answers from a local knowledge base and abstains when no sufficiently relevant record exists.
## 2. Features implemented
Dashboard, chat, quick questions, source inspection, retrieval scores, searchable category-filtered FAQ explorer, CSV exports, admin CRUD, prompt lab, query analytics, feedback and test studio. Thirty fictional FAQs cover six categories.
## 3. Architecture and workflow
Student → Streamlit → token normalization and synonym mapping → SQLite FAQ matching → safety gate → approved answer (mock or verified live mode) → query history and feedback. Administrator → validation → parameterized SQLite writes. The score is twice the shared token count divided by the combined token counts. The gate requires score ≥ 0.58, query coverage ≥ 0.75 and at least two meaningful tokens; suspicious instruction phrases are blocked. This is a heuristic, not a guarantee.
## 4. Database design
faq: faq_id (primary key), question (unique), answer, category, last_updated. history: query_id, user_question, response, matched_faq_id (foreign key), score, status, mode, timestamp. feedback: query_id (primary and foreign key), rating. Deleting a FAQ nulls historical references. Feedback is one rating per query.
## 5. Screenshots
Pending actual browser execution. Follow screenshots/README.md and insert genuine screenshots here before submission.
## 6. Prompts used
See PROMPT_HISTORY.md for the available actual user prompts and assistant design decisions. Runtime prompts are in assistant.py. The three strategies retain a shared retrieval gate. Mock mode returns approved text, so it does not demonstrate actual model differences.
## 7. Testing performed
Six automated backend tests passed: seed, known retrieval, unknown retrieval, CRUD, validation, history/feedback. Browser checks and live API tests remain pending. Run Test Studio and verify the screenshot checklist locally.
## 8. Limitations and improvements
Fictional policies, no admin authentication, heuristic matching may reject paraphrases or accept ambiguous queries, no conversational follow-up resolution, local SQLite only. Live mode accepts exact approved text only. Future work: authenticated roles, semantic retrieval with calibrated abstention, verified institutional data and privacy controls.
## 9. Learning outcomes
System versus user instructions, grounded context, abstention, input validation, relational persistence, modular Python, Streamlit, environment configuration and reproducible testing.
