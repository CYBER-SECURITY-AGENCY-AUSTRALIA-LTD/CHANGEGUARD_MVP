import hmac
from decimal import Decimal

from fastapi import APIRouter
from fastapi import Header, HTTPException
from pydantic import BaseModel, Field

from config.settings import get_payment_change_api_key

router = APIRouter()


class PaymentChangeRequest(BaseModel):
    old_account: str = Field(min_length=1)
    new_account: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    change_method: str = Field(min_length=1)


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/api/check-payment-change")
def check_payment_change(
    request: PaymentChangeRequest,
    api_key: str | None = Header(default=None, alias="X-API-KEY"),
) -> dict[str, str | bool]:
    configured_key = get_payment_change_api_key()
    if configured_key is None:
        raise HTTPException(
            status_code=503,
            detail="Payment change API is not configured",
        )
    if api_key is None or not hmac.compare_digest(
        api_key.encode("utf-8"),
        configured_key.encode("utf-8"),
    ):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    account_changed = request.old_account != request.new_account
    return {
        "status": "review_required" if account_changed else "no_change",
        "change_detected": account_changed,
    }
