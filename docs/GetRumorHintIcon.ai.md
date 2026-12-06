+++
title = "GetRumorHintIcon"
api_version = "101051"
category = "General"
+++

# GetRumorHintIcon

Returns the texture name for the icon of a specific hint in a rumor.

## Signature

```lua
GetRumorHintIcon(integer pendingRumorId, luaindex hintIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the rumor. |
| hintIndex | luaindex | The index of the hint. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name of the hint icon. |

## Example

```lua
local icon = GetRumorHintIcon(rumorId, 1)
