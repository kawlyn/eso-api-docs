+++
title = "GetRumorHintDisplayName"
api_version = "101051"
category = "General"
+++

# GetRumorHintDisplayName

Returns the display name of a hint for a specific pending rumor.

## Signature

```lua
GetRumorHintDisplayName(integer pendingRumorId, luaindex hintIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |
| hintIndex | luaindex | The index of the hint. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the hint. |

## Example

```lua
local hintName = GetRumorHintDisplayName(rumorId, 1)
