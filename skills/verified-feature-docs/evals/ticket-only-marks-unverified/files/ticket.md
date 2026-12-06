# HWMS-2502: Auto-release expired holds

**Type:** Feature · **Area:** Inventory · **Release:** 26.5

## Description

Holds should be able to expire. Admin sets a default hold duration per site; when a hold passes its expiry it is released automatically by the nightly job.

## Acceptance criteria

1. New site setting "Default hold duration (days)", blank by default (no expiry).
2. When placing a hold, the warehouse user can override the expiry date.
3. The nightly job releases holds whose expiry date has passed.
4. Released holds show "Expired" as the release reason in hold history.
