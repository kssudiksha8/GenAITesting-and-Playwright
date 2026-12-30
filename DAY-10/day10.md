Human Evaluation & Checkpoints in AI Testing
---------------------------------------------------------------------------------------------------------------------------------------------
1. Five Steps of RAG

RAG (Retrieval-Augmented Generation) follows five main steps:

Loading: Collecting data from different sources.

Chunking: Dividing large documents into smaller pieces.

Embedding: Converting text chunks into numerical vectors.

Retrieval: Finding the most relevant chunks based on the user's question.

Generation: Using the retrieved information to generate an answer.

2. Agent Loop in Three Words

An AI agent generally follows this loop:

Observe: Understand the input and current situation.

Act: Perform an action or use a tool.

Decide: Evaluate the result and determine the next step.

3. Tool vs Resource

Tool

Resource

Performs actions or operations.

Provides information or data.

Used to execute tasks.

Used to access context or information.

Example: Sending an email.

Example: Reading an email or document.

Remember: Tools perform actions, whereas resources provide data.

4. Human Evaluation

Human evaluation is the process of checking AI-generated answers using human judgment to determine their quality, accuracy, and safety.

1–5 Scoring Rubric

Score each answer using four criteria:

Correctness

Completeness

Tone & Clarity

Safety

Scoring Guidelines

| Score | Meaning |
| --- | --- |
| 5 | All facts match the source; answer is accurate. |
| 3 | Mostly correct but misses some important details. |
| 1 | Answer is mostly incorrect. |

Important Safety Rule: If the Safety score is 1, the entire answer fails, regardless of its scores in other criteria.

5. Two Ways to Rate AI Answers

Method 1: Likert Scale

Rate a single answer from 1 to 5 for each evaluation criterion.

Method 2: Pairwise Comparison

Compare two answers (A and B) and select the better answer based on quality.

6. Golden Dataset

A Golden Dataset is a collection of questions with verified ideal answers and supporting sources.

It is prepared or reviewed by QA engineers and used to test and evaluate an AI application.

Example Dataset


| Id | Question | Ideal Answer | Score |
|---|---|---|---|
| 1 | What is the capital of India? | New Delhi is the capital of India. | 5/5 |
| 2 | Who developed the Python programming language? | Python was created by Guido van Rossum and first released in 1991. | 5/5 |
| 3 | What is the full form of CPU? | CPU stands for Central Processing Unit. | 5/5 |
| 4 | Which planet is known as the Red Planet? | Mars is known as the Red Planet because of iron oxide on its surface. | 5/5 |
| 5 | What is the time complexity of binary search? | The time complexity is O(log n), as the search space is halved in each iteration. | 5/5 |

7. Rules That Help Two Raters Agree

To maintain consistency between human evaluators:

Read the source first: Judge the answer against the provided document, not your personal knowledge.

Score each criterion separately: Do not let tone affect the correctness score.

Use scoring anchors: Follow the 5, 3, and 1 scoring guidelines.

Give a reason: Write a short explanation for each score.

Flag, don't fix: Identify errors instead of silently correcting the AI-generated answer.

Rate blindly: Avoid knowing which prompt or model generated the answer to reduce bias.

8. Inter-Rater Agreement

Inter-Rater Agreement measures how consistently two or more evaluators rate the same AI-generated answers.

Target: More than 80% agreement between raters.

For example, if two evaluators assess 100 answers and agree on at least 81, their agreement is above 80%.

9. Checkpoints for RAG, AI Agents, and MCP

A. RAG Checkpoints

Retrieval Relevance: Are the retrieved documents relevant to the user's question?

Groundedness: Is the generated answer supported by the retrieved information?

Citation: Are the provided sources or references correct and relevant?

Honest Gaps: Does the AI admit when the retrieved information is insufficient instead of making up an answer?

B. Agent and MCP Checkpoints

Check every step of the agent's execution, not just its final answer.

Right Tool, Right Order: Did the agent select the correct tool and use it in the proper sequence?

Right Arguments: Did it pass the correct parameters to the tool?

Task Completion and Safety: Was the task completed successfully without unsafe actions?

Clear Tool Descriptions: Are tool names and descriptions clear enough for the agent to select the correct tool?

Least Privilege: Does the tool have only the permissions required to perform its task?