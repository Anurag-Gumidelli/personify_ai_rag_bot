# Response Length Configuration

## Summary of Changes

The chatbot has been configured to provide concise responses:

### Response Length Limits
- **Most responses**: Under 50 words
- **Maximum response**: 100-150 words
- **Expansion**: Only when question explicitly requires detailed explanation

## Configuration Details

### 1. Environment Variables (`.env`)
The LLM model is read from the `.env` file:

```bash
LLM_MODEL=gpt-4-turbo-preview  # Can be changed to any OpenAI model
LLM_MAX_TOKENS=200             # Limits response to ~150 words
```

### 2. System Prompt (`prompt_builder.py`)
Added critical response length requirements to the system prompt:

```
CRITICAL RESPONSE LENGTH REQUIREMENTS:
- Keep most responses under 50 words
- Maximum response length: 100-150 words
- Only expand beyond 50 words if the question explicitly requires detailed explanation
- Be concise and direct - avoid unnecessary elaboration
```

### 3. Token Limit (`config.py`)
Reduced `llm_max_tokens` from 1000 to 200:
- 200 tokens ≈ 150 words (at ~0.75 tokens per word)
- This enforces a hard limit on response length

### 4. Fallback Response
Shortened fallback response from ~40 words to ~30 words for consistency.

## How It Works

1. **Pydantic Settings** reads environment variables from `.env` file
2. **System prompt** instructs the LLM to be concise
3. **Token limit** enforces maximum response length
4. **Both constraints** work together to ensure brief responses

## Testing

To verify the configuration:

```bash
# Check current settings
python -c "from app.core.config import settings; print(f'Model: {settings.llm_model}'); print(f'Max tokens: {settings.llm_max_tokens}')"

# Test with short question
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is your name?"}'

# Test with detailed question
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me in detail about your Python experience and all the projects you have built with it"}'
```

## Customization

To change response length limits:

1. **Adjust token limit** in `.env`:
   ```bash
   LLM_MAX_TOKENS=300  # For longer responses (~225 words)
   ```

2. **Modify prompt** in `backend/app/services/llm/prompt_builder.py`:
   - Change word count requirements in the system prompt

3. **Change model** in `.env`:
   ```bash
   LLM_MODEL=gpt-4o-mini  # Faster, cheaper model
   LLM_MODEL=gpt-4        # More capable model
   ```

## Word Count Guidelines

| Token Limit | Approximate Words | Use Case |
|-------------|------------------|----------|
| 100 | ~75 words | Very brief answers |
| 200 | ~150 words | Current setting (concise) |
| 300 | ~225 words | Moderate detail |
| 500 | ~375 words | Detailed explanations |

## Notes

- The LLM model is automatically read from the `.env` file via Pydantic's `BaseSettings`
- No code changes needed to switch models - just update `.env`
- The `case_sensitive = False` setting allows both `LLM_MODEL` and `llm_model` in `.env`
- Token limits are enforced by OpenAI API, not by our code
