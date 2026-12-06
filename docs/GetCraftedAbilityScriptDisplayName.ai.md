+++
title = "GetCraftedAbilityScriptDisplayName"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityScriptDisplayName

Returns the display name of a crafted ability script based on the provided script ID.

## Signature

```lua
GetCraftedAbilityScriptDisplayName(craftedAbilityScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the crafted ability script. |

## Example

```lua
local scriptId = 12345
local displayName = GetCraftedAbilityScriptDisplayName(scriptId)
