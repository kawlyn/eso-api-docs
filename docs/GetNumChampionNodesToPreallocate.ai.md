+++
title = "GetNumChampionNodesToPreallocate"
api_version = "101051"
category = "General"
+++

# GetNumChampionNodesToPreallocate

Returns the number of champion nodes to preallocate for the star texture control pool.

## Signature

```lua
GetNumChampionNodesToPreallocate()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNodes | integer | The number of nodes to preallocate. |

## Example

```lua
local numNodes = GetNumChampionNodesToPreallocate()
for i = 1, numNodes do
    -- Preallocate star texture controls
end
