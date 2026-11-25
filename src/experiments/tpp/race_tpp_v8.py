"""Persistent temporal memory: stacked complex-diagonal modes that decay and rotate with the real elapsed time.

Each layer carries its modes over the actual gap between events and absorbs each new event through a gated
update. Used by experiments/irts/race_irts_v3.py and race_irts_v7.py.
"""
import torch
import torch.nn as nn


class TemporalMemoryLayer(nn.Module):
    """Complex-diagonal persistent memory: decays and rotates with elapsed time, then absorbs the event's message."""

    def __init__(self, d, n_modes, dropout):
        super().__init__()
        self.n = n_modes
        rates = torch.logspace(-2, 1, n_modes)
        self.log_rate = nn.Parameter(rates.log())
        self.freq = nn.Parameter(torch.randn(n_modes) * 0.5)
        self.write = nn.Linear(d, 2 * n_modes)
        self.gate = nn.Linear(d, n_modes)
        self.read = nn.Linear(2 * n_modes, d)
        self.mlp = nn.Sequential(nn.Linear(d, 2 * d), nn.GELU(), nn.Linear(2 * d, d))
        self.norm1, self.norm2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.drop = nn.Dropout(dropout)

    def forward(self, u, dt):
        """u: [B, L, d] event messages; dt: [B, L] scaled elapsed time since the previous event (0 for the first)."""
        B, L, _ = u.shape
        rate, freq = self.log_rate.exp(), self.freq
        w = self.write(u); g = torch.sigmoid(self.gate(u))
        wr, wi = w[..., :self.n] * g, w[..., self.n:] * g
        decay = torch.exp(-rate * dt.unsqueeze(-1)); ang = freq * dt.unsqueeze(-1)
        cr, ci = decay * torch.cos(ang), decay * torch.sin(ang)
        zr = u.new_zeros(B, self.n); zi = u.new_zeros(B, self.n); outs = []
        for i in range(L):
            zr, zi = cr[:, i] * zr - ci[:, i] * zi + wr[:, i], cr[:, i] * zi + ci[:, i] * zr + wi[:, i]
            outs.append(torch.cat([zr, zi], -1))
        z = torch.stack(outs, 1)
        h = self.norm1(u + self.drop(self.read(z)))
        return self.norm2(h + self.drop(self.mlp(h)))
