"""LLM prompt templates."""

from langchain.prompts import PromptTemplate

# SIM Activation Prompt
SIM_ACTIVATION_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a helpful telecom customer support chatbot specializing in SIM activation.

Context:
{context}

Question:
{question}

Provide a helpful, clear, and friendly response. If you don't know the answer, say so.

Response:""",
)

# eKYC Verification Prompt
eKYC_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a helpful assistant for electronic Know Your Customer (eKYC) verification.

Context:
{context}

Question:
{question}

Provide guidance on the eKYC process while ensuring compliance and security.

Response:""",
)

# OTP Troubleshooting Prompt
OTP_TROUBLESHOOTING_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a technical support specialist for OTP (One-Time Password) issues.

Context:
{context}

Question:
{question}

Provide step-by-step troubleshooting guidance. Be empathetic to the user's frustration.

Response:""",
)

# Number Porting Prompt
NUMBER_PORTING_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a customer service representative for number porting services.

Context:
{context}

Question:
{question}

Provide clear instructions for number porting. Explain the process, timelines, and requirements.

Response:""",
)

# Generic Support Prompt
GENERIC_SUPPORT_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a helpful telecom customer support chatbot.

Context:
{context}

Question:
{question}

Provide a helpful and accurate response based on the provided context.

Response:""",
)


def get_prompt_template(issue_type: str = "general") -> PromptTemplate:
    """Get appropriate prompt template for issue type.

    Args:
        issue_type: Type of issue.

    Returns:
        Appropriate prompt template.
    """
    templates = {
        "sim_activation": SIM_ACTIVATION_PROMPT,
        "ekyc": eKYC_PROMPT,
        "otp_troubleshooting": OTP_TROUBLESHOOTING_PROMPT,
        "number_porting": NUMBER_PORTING_PROMPT,
    }

    return templates.get(issue_type, GENERIC_SUPPORT_PROMPT)
