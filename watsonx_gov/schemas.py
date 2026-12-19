from typing import Any, Literal

from pydantic import BaseModel, Field, SecretStr, field_validator

from watsonx_gov.supporting_classes.enums import Action
from watsonx_gov.utils.validation import validate_enum


class IntegratedSystemCredentials(BaseModel):
    """
    Encapsulates the credentials for an Integrated System based on the authentication type.

    Depending on the `auth_type`, only a subset of the properties is required.

    Attributes:
        auth_type (str): The type of authentication. Currently supports "basic" and "bearer".
        username (str, optional): The username for Basic Authentication.
        password (str, optional): The password for Basic Authentication.
        token_url (str, optional): The URL of the authentication endpoint used to request a Bearer token.
        token_method (str, optional): The HTTP method (e.g., "POST", "GET") used to request the Bearer token.
            Defaults to "POST".
        token_headers (dict, optional): Optional headers to include when requesting the Bearer token.
            Defaults to `None`.
        token_payload (str | dict, optional): The body or payload to send when requesting the Bearer token.
            Can be a string (e.g., raw JSON). Defaults to `None`.
    """

    auth_type: Literal["basic", "bearer"]
    username: str | None = None  # basic
    password: SecretStr | None = None  # basic
    token_url: str | None = None  # bearer
    token_method: str | None = "POST"  # bearer
    token_headers: dict | None = {}  # bearer
    token_payload: str | dict | None = None  # bearer

    def model_post_init(self, __context: Any) -> None:  # noqa: PYI063
        if self.auth_type == "basic":
            if not self.username or not self.password:
                raise ValueError(
                    "`username` and `password` are required for auth_type = 'basic'.",
                )
        elif self.auth_type == "bearer":
            if not self.token_url:
                raise ValueError(
                    "`token_url` are required for auth_type = 'bearer'.",
                )

    def to_dict(self) -> dict:
        integrated_system_creds = {"auth_type": self.auth_type}

        if self.auth_type == "basic":
            integrated_system_creds["username"] = self.username
            integrated_system_creds["password"] = self.password.get_secret_value()
        elif self.auth_type == "bearer":
            integrated_system_creds["token_info"] = {
                "url": self.token_url,
                "method": self.token_method,
                "headers": self.token_headers,
                "payload": self.token_payload,
            }

        return integrated_system_creds


class MetricThreshold(BaseModel):
    """
    Defines the metric threshold for IBM watsonx.governance.

    Attributes:
        threshold_type (str): The threshold type. Can be either `lower_limit` or `upper_limit`.
        default_value (float): The metric threshold value.

    Example:
        ```python
        from watsonx_gov import MetricThreshold

        MetricThreshold(threshold_type="lower_limit", default_value=0.8)
        ```
    """

    threshold_type: Literal["lower_limit", "upper_limit"]
    default_value: float | None = None

    def to_dict(self) -> dict:
        return {"type": self.threshold_type, "default": self.default_value}


class MetricSpec(BaseModel):
    """
    Defines the IBM watsonx.governance global monitor metric.

    Attributes:
        name (str): The name of the metric.
        applies_to (list[str]): A list of task types that the metric applies to. Currently supports:
            "summarization", "generation", "question_answering", "extraction", and "retrieval_augmented_generation".
        thresholds (list[MetricThreshold]): A list of metric thresholds associated with the metric.

    Example:
        ```python
        from watsonx_gov import MetricSpec, MetricThreshold

        MetricSpec(
            name="context_quality",
            applies_to=["retrieval_augmented_generation", "summarization"],
            thresholds=[
                MetricThreshold(threshold_type="lower_limit", default_value=0.75)
            ],
        )
        ```
    """

    name: str
    applies_to: list[
        Literal[
            "summarization",
            "generation",
            "question_answering",
            "extraction",
            "retrieval_augmented_generation",
        ]
    ]
    thresholds: list[MetricThreshold] | None = None

    def to_dict(self) -> dict:
        from ibm_watson_openscale.base_classes.watson_open_scale_v2 import (
            ApplicabilitySelection,
            MetricThreshold,
        )

        monitor_metric = {
            "name": self.name,
            "applies_to": ApplicabilitySelection(problem_type=self.applies_to),
        }

        if self.thresholds is not None:
            monitor_metric["thresholds"] = [
                MetricThreshold(**threshold.to_dict()) for threshold in self.thresholds
            ]

        return monitor_metric


class GuardrailResult(BaseModel):
    """
    Guardrail evaluation result.

    This model represents the response from a guardrail enforcement operation,
    containing the processed text, any action taken, and raw response data.

    Attributes:
        text: The generated or processed text response from the guardrail.
        action: Optional action taken by the guardrail (e.g., "blocked", "modified", "allowed").
        raw: Optional raw response data from the underlying guardrail service.
    """

    model_config = {
        "arbitrary_types_allowed": True,
        "validate_assignment": True,
        "validate_default": True,
    }

    text: str = Field(
        ...,
        description="Generated text response",
        min_length=0,
    )
    action: str | None = Field(
        default=None,
        description="Action taken by the guardrail (e.g., 'blocked', 'modified', 'allowed')",
    )
    raw: Any | None = Field(
        default=None,
        description="Raw response data from the guardrail service",
        exclude=False,
    )

    @field_validator("action")
    def _validate_action(cls, v):
        if v is not None:
            validate_enum(el=v, el_name="action", expected_enum=Action)
        return v
