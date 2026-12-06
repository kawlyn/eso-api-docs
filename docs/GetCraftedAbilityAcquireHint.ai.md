+++
title = "GetCraftedAbilityAcquireHint"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityAcquireHint

Returns the acquire hint string for a specific crafted ability ID.

## Signature

```lua
GetCraftedAbilityAcquireHint(integer craftedAbilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| acquireHint | string | The acquire hint string for the ability. |

## Example

```lua
local acquireHint = GetCraftedAbilityAcquireHint(craftedAbilityId)
