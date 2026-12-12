from ibm_cloud_sdk_core.authenticators import IAMAuthenticator as IAMAuth


class IAMAuthenticator(IAMAuth):
    """
    IBM IAMAuthenticator Authenticator.

    Attributes:
        api_key (str): The IAM api key.
        url (str, optional): The URL representing the IAM token service endpoint. If not specified, a suitable default value is used.
        client_id (str, optional): The client_id and client_secret fields are used to form
            a "basic" authorization header for IAM token requests. Defaults to None.
        client_secret (str, optional): The client_id and client_secret fields are used to form
            a "basic" authorization header for IAM token requests. Defaults to None.
        disable_ssl_verification (bool, optional): A flag that indicates whether verification of
        the server's SSL certificate should be disabled or not. Defaults to False.
        headers (dict, optional): Default headers to be sent with every IAM token request. Defaults to None.
        proxies (dict, optional): Dictionary for mapping request protocol to proxy URL. Defaults to None.
        scope (str, optional): The "scope" to use when fetching the bearer token from the IAM token server.
        This can be used to obtain an access token with a specific scope.
    """

    def __init__(
        self,
        api_key: str,
        *,
        url: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        disable_ssl_verification: bool = False,
        headers: dict[str, str] | None = None,
        proxies: dict[str, str] | None = None,
        scope: str | None = None,
    ) -> None:
        base_kwargs = {
            "apikey": api_key,
            "url": url,
            "client_id": client_id,
            "client_secret": client_secret,
            "disable_ssl_verification": disable_ssl_verification,
            "headers": headers,
            "proxies": proxies,
            "scope": scope,
        }

        self._base_authenticator = IAMAuth(**base_kwargs)
        super().__init__(**base_kwargs)
