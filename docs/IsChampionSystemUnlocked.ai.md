+++
title = "IsChampionSystemUnlocked"
api_version = "101051"
category = "General"
+++

# IsChampionSystemUnlocked

Checks whether the player has unlocked the Champion system.

## Signature

```lua
IsChampionSystemUnlocked()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlocked | bool | True if the Champion system is unlocked, false otherwise. |

## Example

```lua
local isChampionUnlocked = IsChampionSystemUnlocked()
if isChampionUnlocked then
    -- Enable champion UI elements
end
