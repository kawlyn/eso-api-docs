+++
title = "GetFastTravelNodeMapPriority"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeMapPriority

Returns the map priority for a fast travel node. Returns `nil` to ignore prioritization rules.

## Signature

```lua
GetFastTravelNodeMapPriority(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapPriority | integer:nilable | The map priority for the node. Returns `nil` to ignore prioritization rules. |

## Example

```lua
local nodeIndex = 1
local mapPriority = GetFastTravelNodeMapPriority(nodeIndex)
if mapPriority then
    -- Handle prioritized node
end
