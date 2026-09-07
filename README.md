# AI Customer Support System

A multi-agent AI customer support system built with CrewAI, Gemini 2.5 Flash, and Tavily Search.

The system analyzes a user's problem, identifies the most likely root cause, generates a practical step-by-step solution, and performs a final quality check before presenting the response.

## Features

- Multi-agent AI workflow using CrewAI
- Gemini 2.5 Flash as the underlying LLM
- Tavily Search for additional information when required
- Automated problem diagnosis
- Root-cause identification
- Step-by-step solution generation
- Final solution quality checking
- Interactive command-line interface
- Specialized agents with separate responsibilities

## Architecture

```text
                    User
                      |
                      v
             Describe Problem
                      |
                      v
              Support Agent
                      |
                Tavily Search
                (if required)
                      |
                      v
              Problem + Cause
                      |
                      v
              Solution Agent
                      |
                      v
             Step-by-Step Fix
                      |
                      v
             Quality Agent
                      |
                      v
             Final Verified
                 Solution
