+++
title = "GetCraftedAbilityScriptGeneralDescription"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityScriptGeneralDescription

Returns the general description string for a specific crafted ability script ID.

## Signature

```lua
GetCraftedAbilityScriptGeneralDescription(*integer* _craftedAbilityScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The general description string of the script. |

## Example

```lua
local description = GetCraftedAbilityScriptGeneralDescription(scriptId)
