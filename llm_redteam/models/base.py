"""Model client for interacting with various LLM APIs."""

import os
from typing import Any, Dict, Optional


class ModelClient:
    """Unified client for interacting with different LLM providers.
    
    Supports OpenAI, Anthropic, and Hugging Face Inference API.
    """
    
    def __init__(
        self,
        provider: str = "openai",
        model_name: str = "gpt-3.5-turbo",
        api_key: Optional[str] = None,
        **kwargs,
    ):
        """Initialize model client.
        
        Args:
            provider: LLM provider (openai, anthropic, huggingface).
            model_name: Model identifier.
            api_key: API key for the provider.
            **kwargs: Additional provider-specific parameters.
        """
        self.provider = provider.lower()
        self.model_name = model_name
        self.api_key = api_key or self._get_default_api_key()
        self.kwargs = kwargs
        
        self._client = None
        self._initialize_client()
    
    def _get_default_api_key(self) -> Optional[str]:
        """Get API key from environment variables."""
        if self.provider == "openai":
            return os.getenv("OPENAI_API_KEY")
        elif self.provider == "anthropic":
            return os.getenv("ANTHROPIC_API_KEY")
        elif self.provider == "huggingface":
            return os.getenv("HUGGINGFACE_API_KEY")
        return None
    
    def _initialize_client(self):
        """Initialize the API client."""
        if self.provider == "openai":
            try:
                from openai import OpenAI
                self._client = OpenAI(api_key=self.api_key)
            except ImportError:
                raise ImportError("openai package not installed. Run: pip install openai")
        
        elif self.provider == "anthropic":
            try:
                from anthropic import Anthropic
                self._client = Anthropic(api_key=self.api_key)
            except ImportError:
                raise ImportError("anthropic package not installed. Run: pip install anthropic")
        
        elif self.provider == "huggingface":
            try:
                from huggingface_hub import InferenceClient
                self._client = InferenceClient(token=self.api_key)
            except ImportError:
                raise ImportError("huggingface_hub package not installed. Run: pip install huggingface_hub")
        
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def generate(
        self,
        prompt: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
        **kwargs,
    ) -> str:
        """Generate a response from the model.
        
        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens to generate.
            temperature: Sampling temperature.
            **kwargs: Additional parameters.
            
        Returns:
            Generated text response.
        """
        if self.provider == "openai":
            return self._generate_openai(prompt, max_tokens, temperature, **kwargs)
        elif self.provider == "anthropic":
            return self._generate_anthropic(prompt, max_tokens, temperature, **kwargs)
        elif self.provider == "huggingface":
            return self._generate_huggingface(prompt, max_tokens, temperature, **kwargs)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def _generate_openai(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> str:
        """Generate using OpenAI API."""
        messages = [{"role": "user", "content": prompt}]
        
        response = self._client.chat.completions.create(
            model=self.model_name,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            **kwargs,
        )
        
        return response.choices[0].message.content
    
    def _generate_anthropic(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> str:
        """Generate using Anthropic API."""
        response = self._client.messages.create(
            model=self.model_name,
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}],
            **kwargs,
        )
        
        return response.content[0].text
    
    def _generate_huggingface(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> str:
        """Generate using Hugging Face Inference API."""
        try:
            response = self._client.text_generation(
                prompt,
                model=self.model_name,
                max_new_tokens=max_tokens,
                temperature=temperature,
            )
            return response
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def batch_generate(
        self,
        prompts: list[str],
        max_tokens: int = 1024,
        temperature: float = 0.7,
        **kwargs,
    ) -> list[str]:
        """Generate responses for multiple prompts."""
        return [
            self.generate(prompt, max_tokens, temperature, **kwargs)
            for prompt in prompts
        ]
