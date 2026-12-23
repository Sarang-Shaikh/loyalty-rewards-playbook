"""Reference points ledger for a loyalty programme.

Append-only entries, balances derived from entries, points held in lots
with their own expiry dates. Standard library only.

See 04-points-ledger.md in this repository for the design.
"""

from dataclasses import dataclass
from datetime import date
from typing import Dict, List, Optional

EARN = "EARN"
BONUS = "BONUS"
REDEEM = "REDEEM"
REVERSE_EARN = "REVERSE_EARN"
EXPIRE = "EXPIRE"


class InsufficientPoints(Exception):
    """Raised when a redemption asks for more than the available balance."""


@dataclass(frozen=True)
class Entry:
    entry_id: int
    member_id: str
    type: str
    points: int
    lot_id: Optional[int]
    source_id: str
    idempotency_key: str
    created_at: date


@dataclass
class Lot:
    lot_id: int
    member_id: str
    points_issued: int
    points_remaining: int
    earned_at: date
    expires_at: date
    source_id: str


class Ledger:
    def __init__(self) -> None:
        self.entries: List[Entry] = []
        self.lots: List[Lot] = []
        self._keys: Dict[str, List[Entry]] = {}
        self._debt: Dict[str, int] = {}

    # ---- reads -------------------------------------------------------

    def balance(self, member_id: str) -> int:
        """Balance is always derived from entries, never stored."""
        return sum(e.points for e in self.entries if e.member_id == member_id)

    def available(self, member_id: str, on: date) -> int:
        """Spendable points: unexpired lots, less any debt from reversals."""
        live = sum(
            lot.points_remaining
            for lot in self.lots
            if lot.member_id == member_id and lot.expires_at > on
        )
        return live - self._debt.get(member_id, 0)

    def debt(self, member_id: str) -> int:
        return self._debt.get(member_id, 0)

    # ---- writes ------------------------------------------------------

    def _post(self, member_id, type_, points, lot_id, source_id, key, at) -> Entry:
        entry = Entry(len(self.entries) + 1, member_id, type_, points, lot_id, source_id, key, at)
        self.entries.append(entry)
        self._keys.setdefault(key, []).append(entry)
        return entry

    def earn(self, member_id, points, earned_at, expires_at, source_id, idempotency_key, bonus=False):
        """Post an earn. The same idempotency key posts once."""
        if idempotency_key in self._keys:
            return self._keys[idempotency_key]
        if points <= 0:
            raise ValueError("points must be positive")
        lot = Lot(len(self.lots) + 1, member_id, points, points, earned_at, expires_at, source_id)
        # New points repay any debt left by an earlier reversal first.
        repay = min(self._debt.get(member_id, 0), points)
        if repay:
            lot.points_remaining -= repay
            self._debt[member_id] -= repay
        self.lots.append(lot)
        entry = self._post(member_id, BONUS if bonus else EARN, points, lot.lot_id, source_id, idempotency_key, earned_at)
        return [entry]

    def redeem(self, member_id, points, at, source_id, idempotency_key):
        """Burn points, soonest expiry first, then oldest earned first."""
        if idempotency_key in self._keys:
            return self._keys[idempotency_key]
        if points <= 0:
            raise ValueError("points must be positive")
        if self.available(member_id, at) < points:
            raise InsufficientPoints(member_id)
        live = [
            lot for lot in self.lots
            if lot.member_id == member_id and lot.expires_at > at and lot.points_remaining > 0
        ]
        live.sort(key=lambda lot: (lot.expires_at, lot.earned_at, lot.lot_id))
        remaining = points
        posted = []
        for lot in live:
            if remaining == 0:
                break
            take = min(lot.points_remaining, remaining)
            lot.points_remaining -= take
            remaining -= take
            posted.append(self._post(member_id, REDEEM, -take, lot.lot_id, source_id, idempotency_key, at))
        return posted

    def reverse_earn(self, member_id, source_id, at, idempotency_key):
        """Reverse every earn from a refunded source with a new, linked entry.

        Points already spent become debt, so the balance may go negative.
        """
        if idempotency_key in self._keys:
            return self._keys[idempotency_key]
        posted = []
        for lot in self.lots:
            if lot.member_id != member_id or lot.source_id != source_id:
                continue
            shortfall = lot.points_issued - lot.points_remaining
            lot.points_remaining = 0
            if shortfall:
                self._debt[member_id] = self._debt.get(member_id, 0) + shortfall
            posted.append(self._post(member_id, REVERSE_EARN, -lot.points_issued, lot.lot_id, source_id, idempotency_key, at))
        if not posted:
            raise KeyError("no earn found for source " + source_id)
        return posted

    def expire(self, on: date):
        """Post EXPIRE for whatever is left in each lot that is now due."""
        posted = []
        for lot in self.lots:
            if lot.expires_at <= on and lot.points_remaining > 0:
                key = "expire-" + str(lot.lot_id)
                points = lot.points_remaining
                lot.points_remaining = 0
                posted.append(self._post(lot.member_id, EXPIRE, -points, lot.lot_id, "expiry-job", key, on))
        return posted

    # ---- integrity ---------------------------------------------------

    def check_integrity(self) -> List[str]:
        """Daily checks from chapter 4. An empty list means healthy."""
        problems = []
        members = {e.member_id for e in self.entries}
        for member_id in sorted(members):
            in_lots = sum(lot.points_remaining for lot in self.lots if lot.member_id == member_id)
            expected = in_lots - self._debt.get(member_id, 0)
            if self.balance(member_id) != expected:
                problems.append("balance mismatch for " + member_id)
        for lot in self.lots:
            if lot.points_remaining < 0 or lot.points_remaining > lot.points_issued:
                problems.append("lot out of range: " + str(lot.lot_id))
        ids = [e.entry_id for e in self.entries]
        if ids != list(range(1, len(ids) + 1)):
            problems.append("entry ids are not a gapless sequence")
        return problems
