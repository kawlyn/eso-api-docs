+++
title = "GetCraftedAbilityDescription"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityDescription

Retrieves the description string for a crafted ability based on the provided ID.

## Signature

```lua
GetCraftedAbilityDescription(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description of the crafted ability. |

## Example

```lua
local description = GetCraftedAbilityDescription(12345)
