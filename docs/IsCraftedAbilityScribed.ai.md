+++
title = "IsCraftedAbilityScribed"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityScribed

Checks whether a crafted ability is scribed.

## Signature

```lua
IsCraftedAbilityScribed(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isScribed | bool | True if the ability is scribed, false otherwise. |

## Example

```lua
local isScribed = IsCraftedAbilityScribed(self.craftedAbilityId)
