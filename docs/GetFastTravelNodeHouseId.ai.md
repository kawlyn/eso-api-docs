+++
title = "GetFastTravelNodeHouseId"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeHouseId

Retrieves the house ID associated with a specific fast travel node index.

## Signature

```lua
GetFastTravelNodeHouseId(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house associated with the node, or 0 if the node is not a house. |

## Example

```lua
for nodeIndex = 1, GetNumFastTravelNodes() do
    local houseId = GetFastTravelNodeHouseId(nodeIndex)
    if houseId ~= 0 then
        -- Logic to handle house
    end
end
