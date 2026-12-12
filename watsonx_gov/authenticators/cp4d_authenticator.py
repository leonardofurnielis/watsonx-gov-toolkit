from typing import Literal

from ibm_cloud_sdk_core.authenticators import CloudPakForDataAuthenticator as CP4DAuth


class CloudPakForDataAuthenticator(CP4DAuth):
    """
    IBM Cloud Pak for Data Authenticator.

    Attributes:
        url (str): The host URL of the Cloud Pak for Data environment.
        username (str, optional): The username for the environment.
        password (str, optional): The password for the environment.
        api_key (str, optional): The API key for the environment, if IAM is enabled.
        disable_ssl_verification (bool, optional): Indicates whether to disable SSL certificate verification.
            Defaults to `False`.
        headers (dict[str, str], optional): Default headers to be sent with every CP4D token request. Defaults to None.
        proxies (dict[str, str], optional): Dictionary for mapping request protocol to proxy URL.
        verify (str, optional): The path to the certificate to use for HTTPS requests.
        instance_id (str, optional): The instance ID. Valid values are "icp" and "openshift".
        version (str, optional): The version of Cloud Pak for Data.
    """

    def __init__(
        self,
        url: str,
        *,
        username: str | None = None,
        password: str | None = None,
        api_key: str | None = None,
        disable_ssl_verification: bool = False,
        headers: dict[str, str] | None = None,
        proxies: dict[str, str] | None = None,
        verify: str | None = None,
        instance_id: Literal["icp", "openshift"] = "openshift",
        version: str | None = None,
    ) -> None:
        base_kwargs = {
            "username": username,
            "password": password,
            "url": url,
            "apikey": api_key,
            "disable_ssl_verification": disable_ssl_verification,
            "headers": headers,
            "proxies": proxies,
            "verify": verify,
        }

        self.base_url = url
        self.instance_id = instance_id
        self.version = version

        self._base_authenticator = CP4DAuth(**base_kwargs)
        super().__init__(**base_kwargs)
