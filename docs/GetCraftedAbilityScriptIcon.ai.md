+++
title = "GetCraftedAbilityScriptIcon"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityScriptIcon

Returns the texture name for the icon of a crafted ability script.

## Signature

```lua
GetCraftedAbilityScriptIcon(integer craftedAbilityScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the icon. |

## Example

```lua
local icon = GetCraftedAbilityScriptIcon(scriptId)
