"""
StateFold Multi-Turn Session Engine.
RAG'ın yapamadığı şey: turlar arası kümülatif durum takibi.
Her tur önceki state'i devralır, çelişkileri çözer, bilgiyi biriktirir.
"""
import time
import uuid
from dataclasses import dataclass, field
from threading import Lock
from typing import Dict, List, Optional


@dataclass
class Turn:
    """Tek bir StateFold turu."""
    turn_id: int
    timestamp: float
    context_preview: str          # ilk 200 karakter
    query: str
    state_ops: list               # [{"op": "ADD/DROP", "fact": "..."}]
    fold: str
    decision: dict
    raw_tokens: int
    fold_tokens: int
    compression_ratio: float
    latency_ms: float


@dataclass
class Session:
    """Multi-turn oturum — kümülatif durum taşır."""
    session_id: str
    created_at: float
    updated_at: float
    active_facts: List[str] = field(default_factory=list)   # canlı durum
    dropped_facts: List[str] = field(default_factory=list)   # düşürülen faktlar (görsel)
    turns: List[Turn] = field(default_factory=list)

    @property
    def turn_count(self) -> int:
        return len(self.turns)

    def to_dict(self) -> dict:
        return {
            "session_id": self.session_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "turn_count": self.turn_count,
            "active_facts": list(self.active_facts),
            "dropped_facts": list(self.dropped_facts),
            "turns": [
                {
                    "turn_id": t.turn_id,
                    "timestamp": t.timestamp,
                    "context_preview": t.context_preview,
                    "query": t.query,
                    "state_ops": t.state_ops,
                    "fold": t.fold,
                    "decision": t.decision,
                    "raw_tokens": t.raw_tokens,
                    "fold_tokens": t.fold_tokens,
                    "compression_ratio": t.compression_ratio,
                    "latency_ms": t.latency_ms,
                }
                for t in self.turns
            ],
        }


class SessionStore:
    """
    Thread-safe in-memory session yöneticisi.
    Turlar arası kümülatif state management:
      - ADD  → active_facts'e ekle
      - DROP → fuzzy match ile active_facts'ten kaldır, dropped_facts'e taşı
    """

    def __init__(self, max_sessions: int = 200, ttl_seconds: int = 3600):
        self._sessions: Dict[str, Session] = {}
        self._lock = Lock()
        self._max = max_sessions
        self._ttl = ttl_seconds

    def create(self) -> Session:
        """Yeni oturum oluştur."""
        with self._lock:
            self._evict_expired()
            sid = uuid.uuid4().hex[:12]
            now = time.time()
            s = Session(session_id=sid, created_at=now, updated_at=now)
            self._sessions[sid] = s
            return s

    def get(self, sid: str) -> Optional[Session]:
        """Oturumu getir (None = yok veya expired)."""
        with self._lock:
            s = self._sessions.get(sid)
            if s and (time.time() - s.updated_at) > self._ttl:
                del self._sessions[sid]
                return None
            return s

    def apply_turn(
        self,
        sid: str,
        context: str,
        query: str,
        state_ops: list,
        fold: str,
        decision: dict,
        raw_tokens: int,
        fold_tokens: int,
        compression_ratio: float,
        latency_ms: float,
    ) -> Session:
        """
        Yeni turu uygula: state_ops'leri kümülatif state'e yansıt.
        DROP → active_facts'ten kaldır (fuzzy substring match)
        ADD  → active_facts'e ekle (duplikat kontrolü)
        """
        with self._lock:
            s = self._sessions.get(sid)
            if s is None:
                raise KeyError(f"Session {sid} not found")

            # State ops uygula
            for op in state_ops:
                fact = op.get("fact", "")
                if not fact:
                    continue

                if op.get("op") == "DROP":
                    fact_lower = fact.lower()
                    new_active = []
                    for af in s.active_facts:
                        # Fuzzy match: eğer DROP fact'i mevcut fact'in bir parçasıysa
                        # veya mevcut fact DROP fact'inin bir parçasıysa → kaldır
                        if fact_lower in af.lower() or af.lower() in fact_lower:
                            s.dropped_facts.append(af)
                        else:
                            new_active.append(af)
                    s.active_facts = new_active

                elif op.get("op") == "ADD":
                    # Duplikat kontrolü
                    fact_lower = fact.lower()
                    if not any(fact_lower == af.lower() for af in s.active_facts):
                        s.active_facts.append(fact)

            # Turn kaydet
            turn = Turn(
                turn_id=len(s.turns) + 1,
                timestamp=time.time(),
                context_preview=context[:200],
                query=query,
                state_ops=state_ops,
                fold=fold,
                decision=decision,
                raw_tokens=raw_tokens,
                fold_tokens=fold_tokens,
                compression_ratio=compression_ratio,
                latency_ms=latency_ms,
            )
            s.turns.append(turn)
            s.updated_at = time.time()
            return s

    def list_sessions(self) -> list:
        """Aktif oturumları listele."""
        with self._lock:
            self._evict_expired()
            return [
                {
                    "session_id": s.session_id,
                    "turn_count": s.turn_count,
                    "active_facts_count": len(s.active_facts),
                    "created_at": s.created_at,
                    "updated_at": s.updated_at,
                }
                for s in self._sessions.values()
            ]

    def delete(self, sid: str) -> bool:
        with self._lock:
            return self._sessions.pop(sid, None) is not None

    def _evict_expired(self):
        """TTL geçmiş oturumları temizle."""
        now = time.time()
        expired = [k for k, v in self._sessions.items() if (now - v.updated_at) > self._ttl]
        for k in expired:
            del self._sessions[k]
        # Max sınırı
        if len(self._sessions) >= self._max:
            oldest = min(self._sessions, key=lambda k: self._sessions[k].updated_at)
            del self._sessions[oldest]


# Singleton
store = SessionStore()
