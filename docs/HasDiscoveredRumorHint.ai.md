+++
title = "HasDiscoveredRumorHint"
api_version = "101051"
category = "General"
+++

# HasDiscoveredRumorHint

Checks if a specific hint for a pending rumor has been discovered.

## Signature

```lua
HasDiscoveredRumorHint(integer pendingRumorId, luaindex hintIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |
| hintIndex | luaindex | The index of the hint to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDiscovered | bool | True if the hint has been discovered, false otherwise. |

## Example

```lua
local rumorId = 12345
local hintIndex = 1
if HasDiscoveredRumorHint(rumorId, hintIndex) then
    -- The hint has been discovered
end
