from typing import Literal

from ibm_cloud_sdk_core.authenticators import MCSPV2Authenticator as MCSPV2Auth


class MCSPV2Authenticator(MCSPV2Auth):
    """
    IBM MCSPV2Authenticator Authenticator.

    Attributes:
        api_key (str): The apikey used to obtain an access token.
        url (str): The base endpoint URL for the MCSP token service.
        scope_collection_type (Literal["accounts", "subscriptions", "services"]): The scope collection type of item(s).
        scope_id (str): The scope identifier of item(s).
        include_builtin_actions (bool, optional): A flag to include builtin actions in the "actions" claim in the
            MCSP access token (default: False).
        include_custom_actions (bool, optional): A flag to include custom actions in the "actions" claim in the
            MCSP access token (default: False).
        include_roles (bool, optional): A flag to include the "roles" claim in the MCSP access token (default: True).
        prefix_roles (bool, optional): A flag to add a prefix with the scope level where the role is defined
            in the "roles" claim (default: False).
        caller_ext_claim (dict, optional): A map (dictionary) containing keys and values to be injected into
            the access token as the "callerExt" claim (default: None).
            The keys used in this map must be enabled in the apikey by setting the
            "callerExtClaimNames" property when the apikey is created.
            This property is typically only used in scenarios involving an apikey with identityType `SERVICEID`.
        disable_ssl_verification (bool, optional):  A flag that indicates whether verification of the server's SSL
            certificate should be disabled or not (default: False).
        headers (dict, optional): Default headers to be sent with every MCSP token request (default: None).
        proxies (dict, optional): Dictionary for mapping request protocol to proxy URL (default: None).
    """

    def __init__(
        self,
        *,
        api_key: str,
        url: str,
        scope_collection_type: Literal["accounts", "subscriptions", "services"],
        scope_id: str,
        include_builtin_actions: bool = False,
        include_custom_actions: bool = False,
        include_roles: bool = True,
        prefix_roles: bool = False,
        caller_ext_claim: dict[str, str] | None = None,
        disable_ssl_verification: bool = False,
        headers: dict[str, str] | None = None,
        proxies: dict[str, str] | None = None,
    ) -> None:
        base_kwargs = {
            "apikey": api_key,
            "url": url,
            "scope_collection_type": scope_collection_type,
            "scope_id": scope_id,
            "include_builtin_actions": include_builtin_actions,
            "include_custom_actions": include_custom_actions,
            "include_roles": include_roles,
            "prefix_roles": prefix_roles,
            "caller_ext_claim": caller_ext_claim,
            "disable_ssl_verification": disable_ssl_verification,
            "headers": headers,
            "proxies": proxies,
        }

        self._base_authenticator = MCSPV2Auth(**base_kwargs)
        super().__init__(**base_kwargs)
