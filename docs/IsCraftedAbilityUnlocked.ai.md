+++
title = "IsCraftedAbilityUnlocked"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityUnlocked

Checks whether a crafted ability is unlocked.

## Signature

```lua
IsCraftedAbilityUnlocked(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the ability is unlocked, false otherwise. |

## Example

```lua
local isUnlocked = IsCraftedAbilityUnlocked(12345)
