+++
title = "GetCraftedAbilityScriptAcquireHint"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityScriptAcquireHint

Returns the acquire hint string for a specific crafted ability script ID.

## Signature

```lua
GetCraftedAbilityScriptAcquireHint(craftedAbilityScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| acquireHint | string | The acquire hint string for the script. |

## Example

```lua
local acquireHint = GetCraftedAbilityScriptAcquireHint(scriptId)
