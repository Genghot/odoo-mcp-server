"""JSON-RPC client for Odoo communication."""

import json
import logging
from dataclasses import dataclass, field

import aiohttp

logger = logging.getLogger(__name__)

SESSION_EXPIRED_CODES = {100, 300}
SESSION_EXPIRED_MESSAGES = {"Session expired", "Odoo Session Expired"}


class OdooError(Exception):
    """Error returned by the Odoo JSON-RPC endpoint."""


class OdooConnectionError(OdooError):
    """Cannot reach the Odoo server."""


class OdooAuthError(OdooError):
    """Authentication failed."""


@dataclass
class OdooClient:
    url: str
    db: str
    login: str
    password: str
    uid: int | None = field(default=None, init=False)
    _session: aiohttp.ClientSession | None = field(default=None, init=False, repr=False)
    _request_id: int = field(default=0, init=False, repr=False)

    @property
    def authenticated(self) -> bool:
        return self.uid is not None

    async def _get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession()
        return self._session

    async def _jsonrpc(self, service: str, method: str, args: list) -> dict:
        self._request_id += 1
        payload = {
            "jsonrpc": "2.0",
            "id": self._request_id,
            "method": "call",
            "params": {
                "service": service,
                "method": method,
                "args": args,
            },
        }
        session = await self._get_session()
        try:
            async with session.post(
                f"{self.url}/jsonrpc",
                json=payload,
                headers={"Content-Type": "application/json"},
            ) as resp:
                body = await resp.text()
        except aiohttp.ClientConnectorError:
            raise OdooConnectionError(f"Connection refused at {self.url}")

        try:
            result = json.loads(body)
        except json.JSONDecodeError:
            raise OdooError(f"Invalid JSON response from Odoo: {body[:200]}")

        if "error" in result:
            error = result["error"]
            message = error.get("message", str(error))
            data = error.get("data", {})
            error_message = data.get("message", message)
            return {"__error__": True, "message": error_message, "data": data}

        return result.get("result", {})

    async def authenticate(
        self,
        url: str | None = None,
        db: str | None = None,
        login: str | None = None,
        password: str | None = None,
    ) -> dict:
        if url:
            self.url = url
        if db:
            self.db = db
        if login:
            self.login = login
        if password:
            self.password = password

        result = await self._jsonrpc(
            "common", "authenticate", [self.db, self.login, self.password, {}]
        )

        if isinstance(result, dict) and result.get("__error__"):
            raise OdooAuthError(
                f"Authentication failed for {self.login}@{self.db}: {result['message']}"
            )

        if not result or result is False:
            raise OdooAuthError(
                f"Authentication failed for {self.login}@{self.db}"
            )

        self.uid = result if isinstance(result, int) else result.get("uid", result)

        return {
            "uid": self.uid,
            "login": self.login,
            "db": self.db,
            "url": self.url,
        }

    async def _ensure_auth(self) -> None:
        if not self.authenticated:
            await self.authenticate()

    def _is_session_expired(self, result: dict) -> bool:
        if not isinstance(result, dict) or not result.get("__error__"):
            return False
        data = result.get("data", {})
        code = data.get("code")
        message = result.get("message", "")
        return (
            code in SESSION_EXPIRED_CODES
            or any(m in message for m in SESSION_EXPIRED_MESSAGES)
        )

    async def execute_kw(
        self,
        model: str,
        method: str,
        args: list | None = None,
        kwargs: dict | None = None,
        _retry: bool = True,
    ) -> object:
        await self._ensure_auth()

        call_args = args or []
        call_kwargs = kwargs or {}

        result = await self._jsonrpc(
            "object",
            "execute_kw",
            [self.db, self.uid, self.password, model, method, call_args, call_kwargs],
        )

        if isinstance(result, dict) and result.get("__error__"):
            if _retry and self._is_session_expired(result):
                logger.info("Session expired, re-authenticating...")
                self.uid = None
                try:
                    await self.authenticate()
                except OdooAuthError:
                    raise OdooError(result["message"])
                return await self.execute_kw(model, method, args, kwargs, _retry=False)
            raise OdooError(result["message"])

        return result

    async def close(self) -> None:
        if self._session and not self._session.closed:
            await self._session.close()
