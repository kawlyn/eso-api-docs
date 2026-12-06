+++
title = "GetCraftedAbilityScriptDescription"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityScriptDescription

Retrieves the description string for a specific crafted ability script.

## Signature

```lua
GetCraftedAbilityScriptDescription(craftedAbilityId, craftedAbilityScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string of the crafted ability script. |

## Example

```lua
local description = GetCraftedAbilityScriptDescription(12345, 67890)
