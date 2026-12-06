+++
title = "GetRumorHintDescription"
api_version = "101051"
category = "General"
+++

# GetRumorHintDescription

Retrieves the description text for a specific hint associated with a pending rumor.

## Signature

```lua
GetRumorHintDescription(integer pendingRumorId, luaindex hintIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |
| hintIndex | luaindex | The index of the hint to retrieve the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the hint. |

## Example

```lua
local description = GetRumorHintDescription(pendingRumorId, hintIndex)
