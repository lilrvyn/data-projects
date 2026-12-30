# Security findings & recommendations

## Flagged brute-force sources
- `185.220.14.7` (Russia) — 75 failed attempts against `admin`
- `45.155.90.12` (Netherlands) — 59 failed attempts against `user017`
- `103.75.201.44` (China) — 47 failed attempts against `user042`

## Recommendations
1. **Rate-limit and lock accounts** after repeated failures (e.g. temporary lock after 10 failed attempts).
2. **Enable MFA**, especially for admin and privileged accounts.
3. **Block or challenge flagged IPs** and alert on 20+ failures from one IP in 24h.
4. **Monitor night-hour failures** — attack traffic peaks when legitimate users are asleep.
5. **Review any successful login** from a flagged IP immediately and force a password reset.
