+++
title = "DoesPlayerHaveLockpickingCompanionBonus"
api_version = "101051"
category = "General"
+++

# DoesPlayerHaveLockpickingCompanionBonus

Checks if the player currently has an active companion bonus affecting lockpicking.

## Signature

```lua
DoesPlayerHaveLockpickingCompanionBonus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerHasCompanionBonus | bool | True if the player has an active lockpicking companion bonus; otherwise, false. |

## Example

```lua
if DoesPlayerHaveLockpickingCompanionBonus() then
    bonusS = GetLockpickingCompanionBonusTimeMS() / 1000
end
