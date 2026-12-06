+++
title = "GetLockpickingCompanionBonusTimeMS"
api_version = "101051"
category = "General"
+++

# GetLockpickingCompanionBonusTimeMS

Returns the duration of the companion bonus for lockpicking in milliseconds.

## Signature

```lua
GetLockpickingCompanionBonusTimeMS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lockpickingCompanionBonusTime | integer | The duration of the companion bonus for lockpicking in milliseconds. |

## Example

```lua
local bonusS = GetLockpickingCompanionBonusTimeMS() / 1000
