+++
title = "IsCompanionAbilityUnlocked"
api_version = "101051"
category = "General"
+++

# IsCompanionAbilityUnlocked

Checks whether a specific companion ability is unlocked for the player.

## Signature

```lua
IsCompanionAbilityUnlocked(abilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the companion ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the ability is unlocked, false otherwise. |

## Example

```lua
local isUnlocked = IsCompanionAbilityUnlocked(12345)
