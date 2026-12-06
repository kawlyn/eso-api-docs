+++
title = "GetCraftedAbilityDisplayName"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityDisplayName

Retrieves the display name of a crafted ability based on the provided ID.

## Signature

```lua
GetCraftedAbilityDisplayName(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the crafted ability. |

## Example

```lua
local name = GetCraftedAbilityDisplayName(craftedAbilityId)
